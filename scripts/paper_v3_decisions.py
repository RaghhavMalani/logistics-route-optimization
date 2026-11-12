"""Sampler, margin, and stress replays on the frozen E1 and E7 cargo support."""

from __future__ import annotations

from dataclasses import replace
from itertools import product

import numpy as np
import pandas as pd

from scripts.paper_e7 import BOOTSTRAPS, WAIT_MEDIAN, WAIT_SLOPE, attach_forecast, rng_for
from scripts.paper_score import ci, cost_tail_metrics, worst_case_ids
from src.portwatch_os.decision.cargo_policy import RuleSettings, decide
from src.portwatch_os.decision.cargo_sampling import PortQuantiles, map_futures, sample_losses, worlds_for
from src.portwatch_os.decision.paper_corpus import cases, prepared, sampling


RULES = ("R1", "R3", "R4")
GRID_RULES = ("R1", "R3")
WIDTHS = (1, 1.5, 2, 3, 5)
SLOPES = (1, 2, 4)
THRESHOLDS = (.01, .05)
MAIN_SAMPLERS = ("E1 clamped", "E1 extrapolated", "E7 base clamped", "E7 static clamped",
                 "E7 base extrapolated", "E7 static extrapolated")
COMPARISONS = (
    ("E1 fallback tails", "E1 clamped", "E1 extrapolated"),
    ("E7 base pressure tails", "E7 base clamped", "E7 base extrapolated"),
    ("E7 calibrated pressure tails", "E7 static clamped", "E7 static extrapolated"),
    ("E7 recalibration with extrapolation", "E7 base extrapolated", "E7 static extrapolated"),
)


def extrapolate(u, low, median, high, lower_bound, upper_bound):
    # Each outside segment is one quarter the length of its adjacent segment.
    raw = np.interp(u, [0, .1, .5, .9, 1],
                    [low - .25 * (median - low), low, median, high, high + .25 * (high - median)])
    return np.clip(raw, lower_bound, upper_bound)


def price_wait(study, world, waits):
    """Feed the sensitivity wait marginal through the unmodified loss evaluator."""
    # A unit-slope proxy spanning 0..100 h makes the existing interpolator an
    # identity on encoded waits. It is used only inside this research replay.
    if not np.all((0 <= waits) & (waits <= 100)):
        raise ValueError("Wait marginal outside the research adapter's encoding range")
    proxy = PortQuantiles(congestion=(0, 50, 100), medianWaitHours=50, waitHoursPerIndexPoint=1,
                          source="RESEARCH · synthetic berth-wait sensitivity encoding")
    uniforms = world.uniforms.copy()
    uniforms[:, 2] = .1 + .8 * waits / 100
    adapted = replace(world, uniforms=uniforms)
    return [sample_losses(study, option.model_copy(update={"port": proxy}), adapted)
            for option in study.options]


def pressure_study(study, row, *, calibrated, k=1, m=1):
    lo, hi = (row.afterLo, row.afterHi) if calibrated else (row.beforeLo, row.beforeHi)
    median = row["median"]
    knots = (max(0, median - k * (median - lo)), median, min(100, median + k * (hi - median)))
    attached = attach_forecast(study, knots, "RESEARCH · frozen E7 synthetic forecast overlay")
    options = tuple(option.model_copy(update={
        "port": option.port.model_copy(update={"waitHoursPerIndexPoint": m * WAIT_SLOPE}),
    }) if option.port else option for option in attached.options)
    return attached.model_copy(update={"options": options}), knots


def choose(study, losses, world, rules, settings):
    return {rule: decide(study, losses, world, RuleSettings(rule=rule, **settings),
                         evaluate_wait=False)["optionId"] for rule in rules}


def score(case, choices):
    oracle = min(cost for _, cost in case.realised.values())
    for rule, option in choices.items():
        _, cost = case.realised[option]
        yield {"case": case.id, "rule": rule, "choice": option, "costUsd": cost, "costRegret": cost - oracle}


def expected_cost(loss):
    value = loss.costs.total
    if value is None:
        raise ValueError(f"Missing total cost for {loss.option.id}")
    return float(value.mean())


def margin_records(case, base, after, world):
    other = {row.option.id: row for row in after}
    ordered = sorted(base, key=lambda r: (expected_cost(r), r.option.id != case.study.keepOptionId, r.option.id))
    winner = ordered[0].option.id
    margin = expected_cost(ordered[1]) - expected_cost(ordered[0]) if len(ordered) > 1 else None
    options = []
    for row in ordered:
        option = row.option
        original = expected_cost(row)
        calibrated = expected_cost(other[option.id])
        no_wait = expected_cost(sample_losses(case.study, option.model_copy(update={"berthExposure": 0}), world))
        no_closure = expected_cost(sample_losses(case.study, option, world, closure_hours=np.zeros(world.samples)))
        wait_before, wait_after = original - no_wait, calibrated - no_wait
        cargo = sum(float(values.mean()) for key, values in row.costs.components.items() if key.startswith("cargo/"))
        options.append({
            "case": case.id, "option": option.id, "originalMeanUsd": original, "calibratedMeanUsd": calibrated,
            "originalWaitCostUsd": wait_before, "calibratedWaitCostUsd": wait_after,
            "originalWaitShare": wait_before / original, "calibratedWaitShare": wait_after / calibrated,
            "waitDeltaUsd": wait_after - wait_before, "originalClosureMarginalShare": (original - no_closure) / original,
            "originalCargoShare": cargo / original,
        })
    change = max(abs(row["waitDeltaUsd"]) for row in options)
    differential = max(abs(row["waitDeltaUsd"] - options[0]["waitDeltaUsd"]) for row in options)
    positive = margin is not None and margin > 1e-9
    return {
        "case": case.id, "winner": winner, "runnerUp": ordered[1].option.id if len(ordered) > 1 else None,
        "optionCount": len(ordered), "marginUsd": margin, "maxAbsWaitDeltaUsd": change,
        "maxRelativeWaitDeltaUsd": differential, "absoluteRatio": change / margin if positive else None,
        "differentialRatio": differential / margin if positive else None,
    }, options


def summary_metrics(margins, options):
    positive = margins[margins.marginUsd > 1e-9]
    rows = [
        {"metric": "positiveMargins", "value": len(positive)},
        {"metric": "tiedMargins", "value": int((margins.marginUsd <= 1e-9).sum())},
        {"metric": "singleOption", "value": int((margins.optionCount < 2).sum())},
    ]
    for name in ("absoluteRatio", "differentialRatio", "maxAbsWaitDeltaUsd", "marginUsd"):
        values = positive[name]
        rows.extend({"metric": name + tag, "value": value} for tag, value in (
            ("Median", values.median()), ("P90", values.quantile(.9)), ("Max", values.max()),
        ))
    for name in ("originalWaitShare", "calibratedWaitShare", "originalClosureMarginalShare", "originalCargoShare"):
        rows.append({"metric": name + "Median", "value": options[name].median()})
    return rows


def summary_difference(reference, compared, bootstrap):
    columns = ["case", "choice", "costRegret"]
    joined = reference[columns].merge(compared[columns], on="case", validate="one_to_one",
                                      suffixes=("Before", "After")).sort_values("case")
    if len(joined) != len(reference) or len(joined) != len(compared):
        raise ValueError("Sensitivity arms have different case support")
    switches = int(joined.choiceBefore.ne(joined.choiceAfter).sum())
    delta = (joined.costRegretAfter - joined.costRegretBefore).to_numpy()
    lower, upper = ci(delta[bootstrap].mean(axis=1))
    return {"pairs": len(joined), "switches": switches, "switchFraction": switches / len(joined),
            "meanRegretBeforeUsd": joined.costRegretBefore.mean(), "meanRegretAfterUsd": joined.costRegretAfter.mean(),
            "deltaRegretUsd": delta.mean(), "deltaLower95Usd": lower, "deltaUpper95Usd": upper}


def sampler_summaries(results, bootstrap):
    comparisons, tails = [], []
    for rule in RULES:
        groups = {variant: results[(results.variant == variant) & (results.rule == rule)].sort_values("case")
                  for variant in MAIN_SAMPLERS}
        for name, before, after in COMPARISONS:
            comparisons.append({"comparison": name, "rule": rule,
                                **summary_difference(groups[before], groups[after], bootstrap)})
        for variant, group in groups.items():
            cost, regret = group.costUsd.to_numpy(), group.costRegret.to_numpy()
            estimates = cost_tail_metrics(cost, regret)
            draws = cost_tail_metrics(cost[bootstrap], regret[bootstrap], maximum=False)
            for metric, estimate in estimates.items():
                worst = metric == "costRegretWorstUsd"
                lower, upper = (None, None) if worst else ci(draws[metric])
                tails.append({
                    "variant": variant, "rule": rule, "pairs": len(group), "metric": metric, "estimate": estimate,
                    "lower95": lower, "upper95": upper,
                    "worstCaseIds": worst_case_ids(group.to_dict("records"), "costRegret") if worst else None,
                })
    return pd.DataFrame(comparisons), pd.DataFrame(tails)


def grid_summaries(grid, bootstrap):
    result = []
    for rule in GRID_RULES:
        group = grid[grid.rule == rule]
        ref = group[(group.k == 1) & (group.m == 1)]
        for (k, m), arm in group.groupby(["k", "m"], sort=True):
            result.append({"rule": rule, "k": k, "m": m, **summary_difference(ref, arm, bootstrap)})
    frame = pd.DataFrame(result)
    cutoffs = []
    for rule in GRID_RULES:
        group = frame[frame.rule == rule].assign(strength=lambda x: x.k * x.m)
        for target in THRESHOLDS:
            hits = group[group.switchFraction >= target].sort_values(["strength", "m", "k"])
            first = {} if hits.empty else hits.iloc[0][["k", "m", "switches", "switchFraction"]].to_dict()
            cutoffs.append({"rule": rule, "threshold": target, "reached": not hits.empty, **first})
    return frame, pd.DataFrame(cutoffs)


def replay(case, frozen, e7, seed, settings):
    native, adaptive_world, _ = prepared(case, seed)
    original = choose(case.study, native, adaptive_world, RULES, settings)
    if original != frozen:
        raise ValueError(f"Original E1 choices changed for {case.id}")
    if any(option.port for option in case.study.options):
        raise ValueError(f"Expected the E1 fallback wait distribution for {case.id}")
    fallback_waits = extrapolate(adaptive_world.uniforms[:, 2], 0, 3, 12, 0, np.inf)
    alternate = price_wait(case.study, adaptive_world, fallback_waits)
    samplers = {
        "E1 clamped": original,
        "E1 extrapolated": choose(case.study, alternate, adaptive_world, RULES, settings),
    }
    config = sampling(seed, case.labels["caseSeed"])
    world = map_futures(case.study, worlds_for(config, config.maxPower))
    row = e7.loc["R1"]
    arms = {}
    for calibrated, name, choice_col in ((False, "base", "originalOption"), (True, "static", "calibratedOption")):
        attached, knots = pressure_study(case.study, row, calibrated=calibrated)
        losses = [sample_losses(attached, option, world) for option in attached.options]
        arms[name] = losses
        chosen = choose(attached, losses, world, RULES, settings)
        if chosen != e7[choice_col].to_dict():
            raise ValueError(f"Frozen E7 choices changed for {case.id}/{name}")
        samplers[f"E7 {name} clamped"] = chosen
        pressure = extrapolate(world.uniforms[:, 2], *knots, 0, 100)
        wait = np.maximum(0, WAIT_MEDIAN + WAIT_SLOPE * (pressure - knots[1]))
        samplers[f"E7 {name} extrapolated"] = choose(
            attached, price_wait(attached, world, wait), world, RULES, settings,
        )
    margin, options = margin_records(case, arms["base"], arms["static"], world)
    sampler_rows = [item | {"variant": variant} for variant, selected in samplers.items()
                    for item in score(case, selected)]
    grid_rows = []
    for k, m in product(WIDTHS, SLOPES):
        scenario, _ = pressure_study(case.study, row, calibrated=True, k=k, m=m)
        losses = [sample_losses(scenario, option, world) for option in scenario.options]
        selected = choose(scenario, losses, world, GRID_RULES, settings)
        grid_rows.extend(item | {"k": k, "m": m} for item in score(case, selected))
    return sampler_rows, margin, options, grid_rows


def run(output, seed):
    import json

    manifest = json.loads((output / "RUN_MANIFEST.json").read_text(encoding="utf-8"))
    frozen = pd.read_csv(output / "data/test-case-scores.csv").query("domain == 'cargo' and scored")
    frozen = frozen[frozen.policy.isin(RULES)].pivot(index="case", columns="policy", values="choice")
    e7 = pd.read_csv(output / "data/e7-cargo-pairs.csv")
    e7 = e7[e7.rule.isin(RULES)].set_index(["case", "rule"]).sort_index()
    if len(frozen) != 182 or frozen.isna().any().any() or len(e7) != len(frozen) * len(RULES):
        raise ValueError("Unexpected frozen cargo support")
    samplers, margins, options, grid = [], [], [], []
    for case, _ in cases("test", "cargo", seed):
        if case and case.id in frozen.index:
            sample, margin, option, cells = replay(
                case, frozen.loc[case.id].to_dict(), e7.loc[case.id], seed, manifest["selected"],
            )
            samplers.extend(sample)
            margins.append(margin)
            options.extend(option)
            grid.extend(cells)
    if {row["case"] for row in margins} != set(frozen.index):
        raise ValueError("Replayed cargo support differs from E1")
    sampler_frame, margin_frame, option_frame, grid_frame = map(pd.DataFrame, (samplers, margins, options, grid))
    sampler_draws = rng_for(seed, 751).integers(len(frozen), size=(BOOTSTRAPS, len(frozen)))
    grid_draws = rng_for(seed, 752).integers(len(frozen), size=(BOOTSTRAPS, len(frozen)))
    comparisons, tails = sampler_summaries(sampler_frame, sampler_draws)
    stress, thresholds = grid_summaries(grid_frame, grid_draws)
    for filename, frame in {
        "data/v3-sampler-cases.csv": sampler_frame, "data/v3-margin-cases.csv": margin_frame,
        "data/v3-margin-options.csv": option_frame, "data/v3-stress-cases.csv": grid_frame,
        "tables/v3-sampler-comparisons.csv": comparisons, "tables/v3-sampler-tails.csv": tails,
        "tables/v3-margin-summary.csv": pd.DataFrame(summary_metrics(margin_frame, option_frame)),
        "tables/v3-stress-grid.csv": stress, "tables/v3-stress-thresholds.csv": thresholds,
    }.items():
        frame.to_csv(output / filename, index=False, lineterminator="\n")
    print(comparisons.to_string(index=False), flush=True)
    print(thresholds.to_string(index=False), flush=True)
