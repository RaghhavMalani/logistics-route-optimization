"""E6 truth-only perturbations over the frozen policy choices."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import timedelta
from math import exp, log, sqrt

import numpy as np
from scipy.special import ndtr, ndtri

from scripts.paper_score import ci, paired
from src.portwatch_os.decision import benchmark as legacy
from src.portwatch_os.decision.cargo_sampling import handling_icdf, map_futures, sample_losses
from src.portwatch_os.decision.commercial import instant
from src.portwatch_os.decision.engine import DecisionEngine
from src.portwatch_os.decision.paper_corpus import DOMAINS, INCUMBENT, TIME_PRICE, evaluate, generate, score

RULES = (INCUMBENT, "R1", "R2", "R3", "R4", "R5")
OBJECTIVES = (("hours", "hoursRegret"), ("USD", "costRegret"))


@dataclass(frozen=True)
class Perturbation:
    name: str
    sigma: float = 1.0
    median: float = 1.0
    rho: float | None = None
    fuel: float = 1.0

    @property
    def changes_closure(self):
        return self.sigma != 1.0 or self.median != 1.0


GRID = (
    Perturbation("Nominal"),
    Perturbation("Heavy tail", sigma=1.5),
    Perturbation("Shorter closure", median=.70),
    Perturbation("Longer closure", median=1.30),
    Perturbation("Correlated delays", rho=.50),
    Perturbation("Fuel shock", fuel=1.50),
    Perturbation("Compound adverse", sigma=1.5, median=1.30, rho=.50, fuel=1.50),
)


def conditional_driver(basis, duration, uniform):
    if duration == 0:
        return float(ndtri(uniform))
    # The 2 h floor and rounding mean the original inverse CDF isn't a point.
    lower = 0.0 if duration == 2 else ndtr(log((duration - .05) / basis.medianHours) / basis.logSigma)
    upper = ndtr(log((duration + .05) / basis.medianHours) / basis.logSigma)
    return float(ndtri(lower + uniform * (upper - lower)))


def perturb_closure(basis, event, truth, driver, scenario):
    if not scenario.changes_closure or truth["fizzled"]:
        return truth
    duration = max(2.0, basis.medianHours * scenario.median * exp(basis.logSigma * scenario.sigma * driver))
    drain = duration * truth["backlogDrainHours"] / truth["closureHours"]
    start = instant(event.first_seen)
    return {
        **truth, "closureHours": round(duration, 1), "backlogDrainHours": round(drain, 1),
        "reopenedAt": (start + timedelta(hours=duration)).isoformat(timespec="seconds"),
        "backlogClearedAt": (start + timedelta(hours=duration + drain)).isoformat(timespec="seconds"),
    }


def cargo_truth(study, truth, driver, raw, scenario):
    duration = truth["closureHours"]
    fraction = truth["backlogDrainHours"] / duration if duration else 0.0
    hidden = study.model_copy(update={"closure": study.closure.model_copy(update={"drainFraction": fraction})})
    world = map_futures(hidden, raw)
    if scenario.rho is not None:
        z = ndtri(raw[0, 0])
        port = scenario.rho * driver + .35 * z[1] + sqrt(1 - scenario.rho**2 - .35**2) * z[2]
        handling = .40 * port + sqrt(1 - .40**2) * z[3]
        world.uniforms[0, 2:4] = ndtr([port, handling])
        world = replace(world, handling_hours=handling_icdf(world.uniforms[:, 3], study.handling))
    world = replace(world, fuel_price=world.fuel_price * scenario.fuel)
    losses = [sample_losses(hidden, option, world, closure_hours=np.array([duration])) for option in study.options]
    return {row.option.id: (float(row.arrival[0] - study.plannedDeliveryHours), float(row.costs.total[0]))
            for row in losses if row.costs.total is not None}


def perturb_case(case, problem, nominal, seed):
    case_seed = case.labels["caseSeed"]
    event, _, truth, _ = legacy._vessel_case(case_seed)
    uniform = np.random.default_rng(np.random.SeedSequence([seed, case_seed, 1007])).random()
    driver = conditional_driver(case.study.closure, truth["closureHours"], uniform)
    raw = np.random.default_rng(np.random.SeedSequence([seed, case_seed, 1009])).random((1, 1, 8))
    selected = {row["policy"]: row for row in nominal if row["policy"] in RULES}
    for scenario in GRID:
        if scenario.name == "Nominal" or (case.domain == "vessel" and not scenario.changes_closure):
            yield from (row | {"scenario": scenario.name, "closureHours": truth["closureHours"]}
                        for row in selected.values())
            continue
        shifted = perturb_closure(case.study.closure, event, truth, driver, scenario)
        if case.domain == "cargo":
            realised = cargo_truth(case.study, shifted, driver, raw, scenario)
        else:
            realised = {oid: (row["delay"], row["delay"] * TIME_PRICE)
                        for oid, row in legacy._vessel_realised(problem, shifted).items() if row["feasible"]}
        stressed = replace(case, realised=realised)
        contingent, _, _ = legacy._robust_pick(problem, truth=shifted)
        for name, nominal_row in selected.items():
            chosen = contingent if name == INCUMBENT else nominal_row["choice"]
            row = score(stressed, name, chosen, nominal_row["decisionMs"])
            yield row | {"scenario": scenario.name, "closureHours": shifted["closureHours"]}


def study_split(split, seed, settings, smoke, *, diagnostics=None):
    """Score each original case once, then reuse its choices across E6 worlds."""
    rows, stressed, errors = [], [], []
    first, count = legacy.CORPORA[split]
    for domain in DOMAINS:
        engine = DecisionEngine(capacity=64)
        for identifier in range(first, first + (2 if smoke else count)):
            try:
                case = generate(domain, identifier, seed, engine)
            except (ValueError, KeyError) as exc:
                errors.append({"id": f"{domain}-{identifier}", "domain": domain, "split": split,
                               "error": f"{type(exc).__name__}: {exc}"})
                continue
            problem = engine.get(f"bm-vsl-{case.labels['caseSeed']}")
            if problem is None:
                raise RuntimeError(f"Frozen routing problem not retained for {case.id}")
            nominal = evaluate(case, seed, **settings, smoke=smoke)
            rows.extend(nominal)
            stressed.extend(perturb_case(case, problem, nominal, seed))
            if diagnostics is not None:
                diagnostics(case, problem, nominal)
    return rows, stressed, errors


def by_policy(rows, domain, scenario):
    grouped = {policy: [] for policy in RULES}
    for row in rows:
        if row["domain"] == domain and row["scenario"] == scenario:
            grouped[row["policy"]].append(row)
    return grouped


def bootstrap_indices(seed, domain, cases, resamples):
    return np.random.default_rng(np.random.SeedSequence([seed, 906, DOMAINS.index(domain)])).integers(
        0, cases, (resamples, cases)
    )


def regret_comparisons(rows, seed, resamples, offered):
    summary = []
    for domain in DOMAINS:
        for scenario in GRID:
            grouped = by_policy(rows, domain, scenario.name)
            for rule in RULES:
                left, right = paired(grouped[rule], grouped[INCUMBENT])
                if not left:
                    continue
                idx = bootstrap_indices(seed, domain, len(left), resamples)
                item = {
                    "domain": domain, "scenario": scenario.name, "rule": rule, "offered": offered,
                    "scored": sum(row["scored"] for row in grouped[rule]), "pairedCases": len(left),
                    "actIsBest": sum(row["actIsBest"] for row in grouped[rule]),
                    "captured": sum(row["captured"] for row in grouped[rule]),
                }
                for label, key in OBJECTIVES:
                    a, b = (np.asarray([row[key] for row in subset]) for subset in (left, right))
                    for metric, statistic in (("mean", np.mean), ("p90", lambda x, axis: np.quantile(x, .90, axis=axis))):
                        own, reference = (float(statistic(values, axis=0)) for values in (a, b))
                        lower, upper = ci(statistic(a[idx], axis=1) - statistic(b[idx], axis=1))
                        summary.append(item | {
                            "objective": label, "statistic": metric, "pairedRegret": own,
                            "pairedIncumbentRegret": reference, "deltaVsIncumbent": own - reference,
                            "lower95": lower, "upper95": upper,
                        })
    return summary


def cargo_gain(rows, seed, resamples):
    def savings(scenario):
        grouped = by_policy(rows, "cargo", scenario)
        robust, r5 = paired(grouped[INCUMBENT], grouped["R5"])
        return {a["case"]: a["costRegret"] - b["costRegret"] for a, b in zip(robust, r5)}

    nominal = savings("Nominal")
    result = []
    for scenario in GRID:
        stressed = savings(scenario.name)
        ids = sorted(nominal.keys() & stressed.keys())
        if not ids:
            continue
        baseline, altered = (np.asarray([values[key] for key in ids]) for values in (nominal, stressed))
        idx = bootstrap_indices(seed, "cargo", len(ids), resamples)
        base_draws, draws = baseline[idx].mean(axis=1), altered[idx].mean(axis=1)
        defined = np.abs(base_draws) > 1e-9
        gain_ci = ci(draws)
        survival_ci = ci(draws[defined] / base_draws[defined])
        result.append({
            "scenario": scenario.name, "pairedCases": len(ids), "nominalGainUsd": float(baseline.mean()),
            "gainUsd": float(altered.mean()), "gainLower95Usd": gain_ci[0], "gainUpper95Usd": gain_ci[1],
            "retainedFraction": float(altered.mean() / baseline.mean()) if abs(baseline.mean()) > 1e-9 else None,
            "retainedLower95": survival_ci[0], "retainedUpper95": survival_ci[1], "ratioResamples": int(defined.sum()),
        })
    return result
