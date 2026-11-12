"""Paired held-out analysis. Cases, rather than simulated futures, are resampled."""

from __future__ import annotations

import warnings

import numpy as np
from scipy.stats import wilcoxon

from src.portwatch_os.decision.paper_corpus import DOMAINS, INCUMBENT, POLICIES, cases, evaluate


def score_split(split, seed, settings, smoke):
    rows, errors = [], []
    for domain in DOMAINS:
        for case, failure in cases(split, domain, seed, smoke=smoke):
            if failure:
                errors.append(failure)
                continue
            rows.extend(evaluate(case, seed, **settings, smoke=smoke))
    return rows, errors


def statistics(rows):
    hours = np.asarray([row["hoursRegret"] for row in rows], dtype=float)
    cost = np.asarray([row["costRegret"] for row in rows], dtype=float)
    acts = np.asarray([row["acted"] for row in rows], dtype=float)
    bad = np.asarray([row["unnecessary"] for row in rows], dtype=float)
    eligible = np.asarray([row["actIsBest"] for row in rows], dtype=float)
    captures = np.asarray([row["captured"] for row in rows], dtype=float)
    elapsed = np.asarray([row["decisionMs"] for row in rows], dtype=float)
    return hours, cost, acts, bad, eligible, captures, elapsed


def divide(a, b):
    return np.divide(a, b, out=np.full(np.shape(a), np.nan), where=b > 0)


def metrics(vectors, *, maxima=True):
    hours, cost, acts, bad, eligible, captures, elapsed = vectors
    result = {}
    for label, values in (("hours", hours), ("costUsd", cost)):
        result[label + "Mean"] = values.mean(axis=-1)
        result[label + "Median"] = np.median(values, axis=-1)
        result[label + "P90"] = np.quantile(values, .9, axis=-1)
        if maxima:
            result[label + "Worst"] = values.max(axis=-1)
    result.update(
        zeroTimeRegret=(hours <= 1e-9).mean(axis=-1),
        zeroCostRegret=(cost <= 1e-9).mean(axis=-1),
        intervention=acts.mean(axis=-1),
        unnecessary=divide(np.nansum(bad, axis=-1), np.isfinite(bad).sum(axis=-1)),
        capture=divide(captures.sum(axis=-1), eligible.sum(axis=-1)),
        decisionMsMedian=np.median(elapsed, axis=-1),
    )
    return result


def paired(left, right):
    a, b = ({row["case"]: row for row in rows if row["scored"]} for rows in (left, right))
    ids = sorted(a.keys() & b.keys())
    return [a[key] for key in ids], [b[key] for key in ids]


def ci(values):
    finite = np.asarray(values)[np.isfinite(values)]
    return tuple(map(float, np.quantile(finite, [.025, .975]))) if len(finite) else (None, None)


MAXIMUM_FIELDS = {"hoursWorst": "hoursRegret", "costUsdWorst": "costRegret"}


def worst_case_ids(rows, field):
    maximum = max(row[field] for row in rows)
    return ", ".join(sorted(row["case"] for row in rows if abs(row[field] - maximum) <= 1e-9))


def compare(rows, seed, resamples, offered, *, domains=DOMAINS, policies=POLICIES, reference=INCUMBENT):
    headlines, intervals, tests = [], [], []
    for domain in domains:
        domain_index = DOMAINS.index(domain)
        by_policy = {p: [row for row in rows if row["domain"] == domain and row["policy"] == p]
                     for p in policies}
        for policy in policies:
            complete = by_policy[policy]
            valid = [row for row in complete if row["scored"]]
            eligible = sum(row["actIsBest"] for row in complete)
            captured = sum(row["captured"] for row in complete)
            summary = metrics(statistics(valid)) if valid else {}
            summary["capture"] = captured / eligible if eligible else None
            headlines.append({
                "domain": domain, "policy": policy, "offered": offered,
                "scored": len(valid), "interventions": sum(row["acted"] for row in valid),
                "unnecessaryInterventions": sum(row["unnecessary"] is True for row in valid),
                "assessableInterventions": sum(row["unnecessary"] is not None for row in valid),
                "captured": captured, "actIsBest": eligible,
                **{k: (float(v) if v is not None and np.isfinite(v) else None) for k, v in summary.items()},
                **{f"{metric}CaseIds": worst_case_ids(valid, field) if valid else None
                   for metric, field in MAXIMUM_FIELDS.items()},
            })
            left, right = paired(complete, by_policy[reference])
            if not left:
                continue
            lv, rv = statistics(left), statistics(right)
            idx = np.random.default_rng(np.random.SeedSequence([seed, 901, domain_index])).integers(
                0, len(left), (resamples, len(left))
            )
            lpoint, rpoint = metrics(lv), metrics(rv)
            lm, rm = (metrics(tuple(vector[idx] for vector in inputs), maxima=False) for inputs in (lv, rv))
            for metric in lpoint:
                delta = lpoint[metric] - rpoint[metric]
                field = MAXIMUM_FIELDS.get(metric)
                draws = () if field else lm[metric] - rm[metric]
                lower, upper = ci(draws)
                intervals.append({"domain": domain, "policy": policy, "metric": metric,
                                  "pairedCases": len(left), "differenceVsIncumbent": float(delta) if np.isfinite(delta) else None,
                                  "lower95": lower, "upper95": upper,
                                  "validResamples": int(np.isfinite(draws).sum()),
                                  "worstCaseIds": worst_case_ids(left, field) if field else None,
                                  "referenceWorstCaseIds": worst_case_ids(right, field) if field else None})
            for metric, a, b in (("hours", lv[0], rv[0]), ("costUsd", lv[1], rv[1])):
                differences = np.round(a - b, 9)
                nonzero = np.count_nonzero(differences)
                with warnings.catch_warnings():
                    warnings.filterwarnings("ignore", message="Sample size too small")
                    p = float(wilcoxon(differences, zero_method="pratt").pvalue) if nonzero else 1.0
                tests.append({"domain": domain, "policy": policy, "regret": metric,
                              "pairedCases": len(left), "nonzeroPairs": nonzero, "pTwoSided": p})
    return headlines, intervals, tests


R2_FALLBACKS = (
    ("R2_keep_current_plan", "current_plan"),
    ("R2_defer_to_incumbent", INCUMBENT),
)
R2_VARIANTS = ("R2", *(name for name, _ in R2_FALLBACKS))
ABLATION_RULES = (INCUMBENT, "time_only", "R1", *R2_VARIANTS, "R3", "R4", "R5")


def cargo_r2_fallbacks(rows):
    cargo = {(row["case"], row["policy"]): row for row in rows if row["domain"] == "cargo"}
    support = sorted(case for (case, policy), keep in cargo.items()
                     if policy == "current_plan" and keep["scored"] and cargo[case, INCUMBENT]["scored"])
    variants = []
    for policy, fallback in R2_FALLBACKS:
        for case in support:
            r2 = cargo[case, "R2"]
            selected = cargo[case, fallback] if r2["choice"] is None else r2
            if not selected["scored"]:
                raise RuntimeError(f"R2 selected an unscoreable option on common support: {case}")
            variants.append(selected | {"policy": policy, "decisionMs": None})
    return variants


def r2_support_summary(headlines, intervals):
    paired_means = {(row["policy"], row["metric"]): row for row in intervals}
    native_count = next(row["scored"] for row in headlines if row["policy"] == "R2")
    records = []
    for row in headlines:
        policy = row["policy"]
        if policy not in R2_VARIANTS or not row["scored"]:
            continue
        time = paired_means[policy, "hoursMean"]
        cost = paired_means[policy, "costUsdMean"]
        records.append({
            "policy": policy, "pairedCases": time["pairedCases"],
            "fallbackCases": row["scored"] - native_count,
            "meanTimeRegretHours": row["hoursMean"], "meanCostRegretUsd": row["costUsdMean"],
            "timeDifferenceHours": time["differenceVsIncumbent"],
            "timeLower95Hours": time["lower95"], "timeUpper95Hours": time["upper95"],
            "costDifferenceUsd": cost["differenceVsIncumbent"],
            "costLower95Usd": cost["lower95"], "costUpper95Usd": cost["upper95"],
        })
    return records


def ablation(rows, seed, resamples, offered):
    summary, intervals, ranks = compare(rows, seed, resamples, offered, domains=("cargo",), policies=ABLATION_RULES)
    # These two contrasts share the cost-aware expected-value rule and its
    # original scoreable intersection. Their signs have different directions.
    _, paired_r1, _ = compare(rows, seed, resamples, offered, domains=("cargo",),
                              policies=("time_only", "R1", "R5"), reference="R1")
    contrasts = []
    for row in paired_r1:
        if row["policy"] == "R1":
            continue
        renamed = {key: value for key, value in row.items() if key != "differenceVsIncumbent"}
        contrasts.append(renamed | {"reference": "R1", "differenceVsReference": row["differenceVsIncumbent"]})
    return summary, intervals, ranks, contrasts


def cost_tail_metrics(cost, regret, *, maximum=True):
    # Use the same upper expected shortfall as the model, across cases here.
    boundary = (95 * cost.shape[-1] - 1) // 100
    var = np.partition(cost, boundary, axis=-1)[..., boundary]
    shortfall = var + np.maximum(cost - var[..., None], 0).mean(axis=-1) / .05
    metrics = {
        "costRegretP90Usd": np.quantile(regret, .9, axis=-1),
        "realisedCostCvar95Usd": shortfall,
        "probabilityCostRegretOver10000": (regret > 10_000).mean(axis=-1),
    }
    if maximum:
        metrics["costRegretWorstUsd"] = regret.max(axis=-1)
    return metrics


def cost_tail_comparisons(rows, seed, resamples, *, domains=DOMAINS, exclude=()):
    records = []
    for domain in domains:
        domain_index = DOMAINS.index(domain)
        policies = (*POLICIES, *R2_VARIANTS[1:]) if domain == "cargo" else POLICIES
        by_policy = {policy: [row for row in rows if row["domain"] == domain and row["policy"] == policy
                              and row["case"] not in exclude]
                     for policy in policies}
        for policy in policies:
            left, right = paired(by_policy[policy], by_policy[INCUMBENT])
            if not left:
                continue
            a, b = (np.asarray([(r["cost"], r["costRegret"]) for r in subset], dtype=float).T
                    for subset in (left, right))
            design = np.random.default_rng(np.random.SeedSequence([seed, 909, domain_index])).integers(
                0, len(left), (resamples, len(left))
            )
            estimate, incumbent = cost_tail_metrics(*a), cost_tail_metrics(*b)
            draws, reference_draws = (cost_tail_metrics(*values[:, design], maximum=False) for values in (a, b))
            for metric, value in estimate.items():
                worst = metric == "costRegretWorstUsd"
                lower, upper = (None, None) if worst else ci(draws[metric])
                delta_lower, delta_upper = (None, None) if worst else ci(draws[metric] - reference_draws[metric])
                records.append({
                    "domain": domain, "policy": policy, "metric": metric, "pairedCases": len(left),
                    "estimate": float(value), "lower95": lower, "upper95": upper,
                    "incumbentEstimate": float(incumbent[metric]),
                    "differenceVsIncumbent": float(value - incumbent[metric]),
                    "differenceLower95": delta_lower, "differenceUpper95": delta_upper,
                    "worstCaseIds": worst_case_ids(left, "costRegret") if worst else None,
                    "referenceWorstCaseIds": worst_case_ids(right, "costRegret") if worst else None,
                })
    return records


def r1_r5_agreement(rows):
    records = []
    for domain in DOMAINS:
        r1, r5 = ([row for row in rows if row["domain"] == domain and row["policy"] == policy and row["scored"]]
                  for policy in ("R1", "R5"))
        left, right = paired(r1, r5)
        records.append({"domain": domain, "r1Scored": len(r1), "r5Scored": len(r5), "pairedCases": len(left),
                        "matchingChoices": sum(a["choice"] == b["choice"] for a, b in zip(left, right, strict=True))})
    return records


def promotion(splits, gate, offered):
    checks = []
    for split, rows in splits.items():
        vessel = [row for row in rows if row["domain"] == "vessel" and row["policy"] == "R5"]
        cargo = [row for row in rows if row["domain"] == "cargo" and row["policy"] == "R5"]
        current = [row for row in rows if row["domain"] == "cargo" and row["policy"] == INCUMBENT]
        valid_vessel = [row for row in vessel if row["scored"]]
        captures, eligible = sum(row["captured"] for row in vessel), sum(row["actIsBest"] for row in vessel)
        left, right = paired(cargo, current)
        p90 = float(np.quantile([row["hoursRegret"] for row in valid_vessel], .9)) if valid_vessel else None
        cost = float(np.quantile([row["costRegret"] for row in left], .9)) if left else None
        reference = float(np.quantile([row["costRegret"] for row in right], .9)) if right else None
        for name, observed, limit in (
            ("vesselCoverage", len(valid_vessel) / offered[split], gate["minimumCoverageFraction"]),
            ("cargoCoverage", sum(row["scored"] for row in cargo) / offered[split], gate["minimumCoverageFraction"]),
            ("vesselCapture", captures / eligible if eligible else None, gate["vesselCaptureMinFraction"]),
            ("vesselP90Hours", p90, gate["vesselP90MaxHours"]),
            ("pairedCargoP90CostUsd", cost, reference * gate["cargoP90CostMaxRatioVsIncumbent"]
             if reference is not None else None),
        ):
            maximum = name in ("vesselP90Hours", "pairedCargoP90CostUsd")
            passed = observed is not None and limit is not None and (observed <= limit if maximum else observed >= limit)
            checks.append({"split": split, "metric": name, "observed": observed, "threshold": limit,
                           "comparison": "<=" if maximum else ">=", "passes": passed,
                           "captured": captures if name == "vesselCapture" else None,
                           "eligible": eligible if name == "vesselCapture" else None,
                           "pairedCases": len(left) if name == "pairedCargoP90CostUsd" else None})
    return checks


def time_only_comparison(rows, seed, resamples):
    cargo = [row for row in rows if row["domain"] == "cargo"]
    left, right = paired([r for r in cargo if r["policy"] == "time_only"], [r for r in cargo if r["policy"] == "R1"])
    if not left:
        return []
    difference = np.asarray([a["cost"] - b["cost"] for a, b in zip(left, right)])
    more = difference > 1e-9
    idx = np.random.default_rng(np.random.SeedSequence([seed, 904])).integers(0, len(left), (resamples, len(left)))
    return [
        {"metric": label, "estimate": value, "lower95": ci(draws)[0], "upper95": ci(draws)[1], "pairedCases": len(left)}
        for label, value, draws in (
            ("timeOnlyCostsMoreFraction", more.mean(), more[idx].mean(axis=1)),
            ("meanExtraUsdAllPairs", difference.mean(), difference[idx].mean(axis=1)),
            ("meanExtraUsdWhenMore", difference[more].mean() if more.any() else None,
             divide((difference * more)[idx].sum(axis=1), more[idx].sum(axis=1))),
        )
    ]
