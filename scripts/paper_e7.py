"""Apply the registered port-pressure overlay to frozen cargo cases and E5 fixtures."""

from __future__ import annotations

import csv
from math import ceil

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from scripts import paper_figures as figs
from src.portwatch_os.decision.cargo_policy import RuleSettings, decide
from src.portwatch_os.decision.cargo_sampling import (
    DIMENSIONS, PortQuantiles, Sampling, map_futures, sample_losses, worlds_for,
)
from src.portwatch_os.decision.paper_corpus import cases, sampling


RULES = ("R1", "R2", "R3", "R4", "R5", "time_only")
BOOTSTRAPS = 10_000
REFERENCE_FUTURES = 4096
WAIT_MEDIAN = 3
WAIT_SLOPE = .36


def rng_for(seed, *components):
    return np.random.default_rng(np.random.SeedSequence([seed, *components]))


def attach_forecast(study, quantiles, source):
    port = PortQuantiles(
        congestion=quantiles, medianWaitHours=WAIT_MEDIAN, waitHoursPerIndexPoint=WAIT_SLOPE,
        source=source,
    )
    options = tuple(
        option.model_copy(update={"port": port}) if option.berthExposure > 0 else option
        for option in study.options
    )
    return study.model_copy(update={"options": options})


def assignments(studies, predictions, seed):
    by_horizon = {}
    for study in studies:
        day = max(1, min(10, ceil(study.plannedDeliveryHours / 24)))
        by_horizon.setdefault(day, []).append(study.problemId)
    assigned = {}
    for day, case_ids in sorted(by_horizon.items()):
        pool = predictions.loc[predictions.horizon_day == day].sort_values(
            ["port_id", "forecast_origin_date"]
        )
        if len(pool) < len(case_ids):
            raise ValueError(f"Insufficient distinct E7 forecast rows for horizon {day}")
        selected = rng_for(seed, 711, day).permutation(len(pool))[:len(case_ids)]
        assigned.update(zip(sorted(case_ids), pool.iloc[selected].itertuples(index=False), strict=True))
    return assigned


def two_arms(study, row, config, rules, settings):
    source = f"RETROSPECTIVE SYNTHETIC OVERLAY · {row.port_id} {row.forecast_origin_date} +{row.horizon_day}d"
    uniforms = worlds_for(config, config.maxPower)
    arms = []
    for lower, upper in ((row.lo80, row.hi80), (row.calLo80, row.calHi80)):
        scenario = attach_forecast(study, (lower, row.median, upper), source)
        world = map_futures(scenario, uniforms)
        losses = [sample_losses(scenario, option, world) for option in scenario.options]
        choices = {}
        for rule in rules:
            if rule == "time_only":
                winner = min(losses, key=lambda x: (
                    x.arrival.mean(), x.option.id != study.keepOptionId, x.option.id
                ))
                choice = winner.option.id
            else:
                params = RuleSettings(rule=rule, q=settings["q"], epsilon=settings["epsilon"])
                choice = decide(scenario, losses, world, params, evaluate_wait=False)["optionId"]
            if choice is None and rule != "R2":
                raise ValueError(f"Unexpected E7 abstention: {study.problemId} {rule}")
            choices[rule] = (choice or study.keepOptionId, choice is None)
        arms.append(choices)
    return arms


def paired_interval(values, rng):
    values = np.asarray(values, dtype=float)
    means = []
    for start in range(0, BOOTSTRAPS, 128):
        indices = rng.integers(len(values), size=(min(128, BOOTSTRAPS - start), len(values)))
        means.extend(values[indices].mean(axis=1))
    lo, hi = np.quantile(means, [.025, .975])
    return float(lo), float(hi)


def assignment_record(row):
    return {
        "port": row.port_id, "forecastOrigin": row.forecast_origin_date,
        "forecastTarget": row.target_date, "horizon": row.horizon_day,
        "beforeLo": row.lo80, "median": row.median, "beforeHi": row.hi80,
        "afterLo": row.calLo80, "afterHi": row.calHi80,
    }


def e1_comparison(cargo, assigned, seed, settings):
    scored = []
    for case in cargo:
        row = assigned[case.id]
        original, calibrated = two_arms(
            case.study, row, sampling(seed, case.labels["caseSeed"]), RULES, settings
        )
        oracle = min(cost for _, cost in case.realised.values())
        for rule in RULES:
            before, abstain_before = original[rule]
            after, abstain_after = calibrated[rule]
            scored.append({
                "case": case.id, "rule": rule, **assignment_record(row),
                "originalOption": before, "calibratedOption": after,
                "originalAbstained": abstain_before, "calibratedAbstained": abstain_after,
                "switched": before != after,
                "originalRegretUsd": case.realised[before][1] - oracle,
                "calibratedRegretUsd": case.realised[after][1] - oracle,
            })
    scores = pd.DataFrame(scored)
    summary = []
    for index, rule in enumerate(RULES):
        block = scores.loc[scores.rule == rule]
        before, after = block.originalRegretUsd, block.calibratedRegretUsd
        switch_lo, switch_hi = paired_interval(block.switched, rng_for(seed, 713, index))
        diff_lo, diff_hi = paired_interval(after - before, rng_for(seed, 713, index))
        summary.append({
            "rule": rule, "pairs": len(block), "switches": int(block.switched.sum()),
            "switchFraction": block.switched.mean(), "switchLower95": switch_lo, "switchUpper95": switch_hi,
            "originalAbstentions": int(block.originalAbstained.sum()),
            "calibratedAbstentions": int(block.calibratedAbstained.sum()),
            "originalMeanRegretUsd": before.mean(), "calibratedMeanRegretUsd": after.mean(),
            "deltaMeanRegretUsd": (after - before).mean(), "deltaLower95Usd": diff_lo, "deltaUpper95Usd": diff_hi,
        })
    return scores, pd.DataFrame(summary)


def e5_comparison(fixtures, assigned, seed, settings):
    rows = []
    for index, (study, reopening) in enumerate(fixtures):
        row = assigned[study.problemId]
        config = Sampling(seed=figs.seed_for(seed, 530 + index))
        original, calibrated = two_arms(study, row, config, ("R1",), settings)
        before, after = original["R1"][0], calibrated["R1"][0]
        uniforms = rng_for(seed, 712, index).random((1, REFERENCE_FUTURES, DIMENSIONS))
        reference = map_futures(study, uniforms)
        closure = None if reopening is None else np.full(REFERENCE_FUTURES, reopening)
        costs = {
            option.id: sample_losses(study, option, reference, closure_hours=closure).costs.total
            for option in study.options
        }
        if any(cost is None for cost in costs.values()):
            raise ValueError(f"Unpriced reference E5 option in {study.problemId}")
        oracle = np.minimum.reduce(list(costs.values()))
        pre, post = costs[before] - oracle, costs[after] - oracle
        lo, hi = paired_interval(post - pre, rng_for(seed, 714, index))
        rows.append({
            "case": study.problemId, **assignment_record(row), "originalOption": before, "calibratedOption": after,
            "switched": before != after, "referenceFutures": REFERENCE_FUTURES,
            "referenceClosure": "recorded reopening" if reopening is not None else "illustrative model",
            "originalMeanRegretUsd": pre.mean(), "calibratedMeanRegretUsd": post.mean(),
            "deltaMeanRegretUsd": (post - pre).mean(), "deltaLower95Usd": lo, "deltaUpper95Usd": hi,
        })
    return pd.DataFrame(rows)


def coverage_plot(table, output):
    coverage = pd.read_csv(table, dtype={"horizon": str})
    fig, axes = plt.subplots(3, 1, figsize=(3.5, 4.1), sharex=True, layout="constrained")
    for ax, (level, group) in zip(axes, coverage.groupby("nominalPercent"), strict=True):
        group = group[group.horizon != "all"]
        day = group.horizon.astype(int)
        ax.axhline(level, color="0.42", linewidth=.8, linestyle=":")
        ax.plot(day, 100 * group.coverageBefore, "o--", label="Original", color=figs.PALETTE[0], ms=3)
        ax.plot(day, 100 * group.coverageAfter, "s-", label="Conformal", color=figs.PALETTE[1], ms=3)
        ax.set_ylabel(f"{level}% band")
        ax.set_ylim(0, 100)
        ax.set_yticks([0, 25, 50, 75, 100])
    axes[0].legend(fontsize=8, loc="upper left", ncols=2)
    axes[-1].set(xlabel="Forecast lead (days)", xticks=[1, 2, 4, 6, 8, 10])
    fig.supylabel("Empirical coverage (%)", fontsize=9)
    figs.save(fig, output, "e7-coverage")


def run(output, seed, settings):
    with (output / "data/test-case-scores.csv").open(newline="", encoding="utf-8") as source:
        support = {
            row["case"] for row in csv.DictReader(source)
            if row["domain"] == "cargo" and row["policy"] == "R1" and row["scored"].lower() == "true"
        }
    cargo = [case for case, _ in cases("test", "cargo", seed) if case and case.id in support]
    if len(cargo) != 182 or {case.id for case in cargo} != support:
        raise ValueError("E7 did not recover the published E1 cargo support")
    fixtures = list(figs.studies(seed))
    predictions = pd.read_csv(output / "data/e7-forecast-predictions.csv")
    assigned = assignments([case.study for case in cargo] + [study for study, _ in fixtures], predictions, seed)
    case_scores, e1 = e1_comparison(cargo, assigned, seed, settings)
    e5 = e5_comparison(fixtures, assigned, seed, settings)
    case_scores.to_csv(output / "data/e7-cargo-pairs.csv", index=False)
    e1.to_csv(output / "tables/e7-cargo-decisions.csv", index=False)
    e5.to_csv(output / "tables/e7-case-studies.csv", index=False)
    coverage_plot(output / "tables/e7-coverage.csv", output / "figures")
    print(e1.to_string(index=False), flush=True)
    print(e5[["case", "originalOption", "calibratedOption", "deltaMeanRegretUsd"]].to_string(index=False), flush=True)
