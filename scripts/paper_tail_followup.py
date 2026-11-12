"""Replay the registered tail-risk diagnostic on the frozen E1 cargo scores."""

from __future__ import annotations

import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np
from scipy.special import xlogy
from scipy.stats import chi2

from scripts import paper_score as scoring
from src.portwatch_os.decision import benchmark as legacy
from src.portwatch_os.decision.cargo_policy import RuleSettings, decide
from src.portwatch_os.decision.cargo_risk import cvar
from src.portwatch_os.decision.cargo_sampling import (
    DIMENSIONS, Sampling, map_futures, sample_losses, worlds_for,
)
from src.portwatch_os.decision.paper_corpus import INCUMBENT, cases, prepared


ROOT = Path(__file__).resolve().parents[1]
FROZEN = "b2106baa015d67a1d494bb063055bd6215ec71d5"
REGISTERED = "8af9442952839e14a6b30e17f0bfd7b3f16d48b5"
PROTOCOL = "paper/TAIL_FOLLOWUP_PROTOCOL.md"
SCORE_INPUT = "paper/data/test-case-scores.csv"
RULES = ("R1", "R2", "R3", "R4", "R5", "time_only")
VAR_RULES = (*RULES, *scoring.R2_VARIANTS[1:])
ALPHAS = (.90, .95)
RESAMPLES = 10_000
TAIL_POWER = 16
TAIL_SCRAMBLES = 8
TAIL_BATCH = 2**12


def canonical(data):
    return data.replace(b"\r\n", b"\n")


def git_show(revision, path):
    return canonical(subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT))


def read_frozen(output):
    subprocess.check_call(["git", "merge-base", "--is-ancestor", REGISTERED, "HEAD"], cwd=ROOT)
    protocol = canonical((ROOT / PROTOCOL).read_bytes())
    if protocol != git_show(REGISTERED, PROTOCOL):
        raise RuntimeError("Tail protocol differs from the committed registration")
    path = output / "data/test-case-scores.csv"
    scores = canonical(path.read_bytes())
    if scores != git_show(FROZEN, SCORE_INPUT):
        raise RuntimeError("Tail replay requires the frozen E1 case scores")
    boolean = {"scored", "actIsBest", "acted", "captured", "unnecessary"}
    numeric = {"hoursRegret", "costRegret", "cost", "hours", "decisionMs"}
    records = []
    with path.open(newline="", encoding="utf-8") as stream:
        for raw in csv.DictReader(stream):
            row = {k: (None if v == "" else v == "True" if k in boolean else float(v) if k in numeric else v)
                   for k, v in raw.items()}
            row["seed"] = int(row["seed"])
            records.append(row)
    return records, sha256(scores).hexdigest(), sha256(protocol).hexdigest()


def cargo_choice_agreement(rows):
    variants = ("R1", *scoring.R2_VARIANTS[1:], "R5")
    options = {rule: {r["case"]: r["choice"] for r in rows
                      if r["domain"] == "cargo" and r["policy"] == rule and r["scored"]}
               for rule in variants}
    original = options["R1"]
    if len(original) != 182 or any(mapping != original for mapping in options.values()):
        raise RuntimeError("Cargo R1, R2 fallbacks and R5 do not have identical choices on full support")
    return {"rules": list(variants), "matchingChoices": len(original), "pairedCases": len(original)}


def outliers(rows):
    flagged = []
    for rule in ("R3", "R4"):
        group = [r for r in rows if r["domain"] == "cargo" and r["policy"] == rule and r["scored"]]
        high = max(r["costRegret"] for r in group)
        flagged.extend(r for r in group if abs(r["costRegret"] - high) <= 1e-9)
    return flagged


def predictive_rows(case, frozen, paired, master, settings):
    losses, futures, _ = prepared(case, master)
    options = {row.option.id: row for row in losses}
    oracle = min(cost for _, cost in case.realised.values())
    for score in (row for row in frozen.values() if row["scored"]):
        cost = case.realised[score["choice"]][1]
        if abs(cost - score["cost"]) > 1e-8 or abs(cost - oracle - score["costRegret"]) > 1e-8:
            raise RuntimeError(f"Realised replay changed {case.id}/{score['policy']}")
    for rule in RULES:
        if rule == "time_only":
            winner = min(losses, key=lambda row: (
                row.arrival.mean(), row.option.id != case.study.keepOptionId, row.option.id
            )).option.id
        else:
            winner = decide(case.study, losses, futures, RuleSettings(rule=rule, **settings))["optionId"]
        if winner != frozen[rule]["choice"]:
            raise RuntimeError(f"Predictive replay changed {case.id}/{rule}")
    for rule, score in paired.items():
        if rule not in VAR_RULES or not score["scored"]:
            continue
        choice = score["choice"]
        cost = options[choice].costs.total
        if cost is None:
            raise RuntimeError(f"Missing predictive total cost: {case.id}/{rule}")
        for alpha, var in zip(ALPHAS, np.quantile(cost, ALPHAS, method="linear"), strict=True):
            excess = score["cost"] - var
            yield {
                "case": case.id, "family": case.labels["family"], "rule": rule,
                "choice": choice, "choiceLabel": options[choice].option.label, "confidence": alpha,
                "realisedCostUsd": score["cost"], "predictiveVarUsd": float(var),
                "predictiveCvar95Usd": cvar(cost), "predictionFutures": futures.samples,
                "exceeded": bool(excess > 0), "excessUsd": float(excess) if excess > 0 else 0.0,
                "fallbackUsed": rule in scoring.R2_VARIANTS[1:] and frozen["R2"]["choice"] is None,
            }


def kupiec(failures, n, expected):
    rate = failures / n
    fitted_ll = xlogy(failures, rate) + xlogy(n - failures, 1 - rate)
    null_ll = xlogy(failures, expected) + xlogy(n - failures, 1 - expected)
    statistic = max(0.0, float(2 * (fitted_ll - null_ll)))
    return statistic, float(chi2.sf(statistic, 1))


def var_summary(rows):
    for rule in VAR_RULES:
        for alpha in ALPHAS:
            group = [row for row in rows if row["rule"] == rule and row["confidence"] == alpha]
            excess = [row["excessUsd"] for row in group if row["exceeded"]]
            expected = round(1 - alpha, 2)
            statistic, pvalue = kupiec(len(excess), len(group), expected)
            yield {
                "rule": rule, "confidence": alpha, "scored": len(group), "exceedances": len(excess),
                "exceedanceRate": len(excess) / len(group), "expectedExceedanceRate": expected,
                "kupiecLr": statistic, "kupiecPValue": pvalue,
                "meanExceedanceUsd": float(np.mean(excess)) if excess else None,
            }


def realised_losses(case, master):
    case_seed = case.labels["caseSeed"]
    _, _, truth, _ = legacy._vessel_case(case_seed)
    duration = truth["closureHours"]
    drain = truth["backlogDrainHours"] / duration if duration else 0.0
    hidden = case.study.model_copy(update={
        "closure": case.study.closure.model_copy(update={"drainFraction": drain}),
    })
    raw = np.random.default_rng(np.random.SeedSequence([master, case_seed, 1009])).random((1, 1, DIMENSIONS))
    world = map_futures(hidden, raw)
    losses = {option.id: sample_losses(hidden, option, world, closure_hours=np.array([duration]))
              for option in case.study.options}
    priced = {option: (float(loss.arrival[0] - hidden.plannedDeliveryHours), float(loss.costs.total[0]))
              for option, loss in losses.items() if loss.costs.total is not None}
    if priced.keys() != case.realised.keys() or any(
        not np.allclose(cost, case.realised[option], rtol=0, atol=1e-8) for option, cost in priced.items()
    ):
        raise RuntimeError(f"Component replay did not reproduce {case.id}")
    return losses, truth, float(world.fuel_price[0])


def model_tail(case, choice, regret, realised_cost, master):
    seed = int(np.random.SeedSequence([master, case.labels["caseSeed"], 930]).generate_state(1)[0])
    config = Sampling(seed=seed, scrambles=TAIL_SCRAMBLES)
    # The offline diagnostic evaluates a longer prefix than the interactive cap.
    uniforms = worlds_for(config, TAIL_POWER)
    counts = np.zeros(3, dtype=np.int64)
    max_regret = -np.inf
    for first in range(0, 2**TAIL_POWER, TAIL_BATCH):
        world = map_futures(case.study, uniforms[:, first:first + TAIL_BATCH, :])
        costs = {option.id: sample_losses(case.study, option, world).costs.total for option in case.study.options}
        if any(cost is None for cost in costs.values()):
            raise RuntimeError(f"Unpriced predictive option in {case.id}")
        selected = costs[choice]
        opportunity_loss = selected - np.minimum.reduce(list(costs.values()))
        max_regret = max(max_regret, float(opportunity_loss.max()))
        counts += [np.count_nonzero(opportunity_loss >= regret), np.count_nonzero(selected >= regret),
                   np.count_nonzero(selected >= realised_cost)]
    total = TAIL_SCRAMBLES * 2**TAIL_POWER
    regret_hits, cost_hits, realised_cost_hits = map(int, counts)
    return {
        "predictiveFutures": total, "modelRegretGeObservedHits": regret_hits,
        "modelRegretGeObservedProbability": regret_hits / total,
        "modelTotalGeObservedRegretHits": cost_hits, "modelTotalGeObservedRegretProbability": cost_hits / total,
        "modelTotalGeRealisedTotalHits": realised_cost_hits,
        "modelTotalGeRealisedTotalProbability": realised_cost_hits / total,
        "largestSimulatedRegretUsd": max_regret,
    }


def breakdown(flagged, studies, master, predictions):
    summaries, components, consignments = [], [], []
    for case_id in sorted(studies):
        case = studies[case_id]
        losses, truth, fuel = realised_losses(case, master)
        minimum = min(cost for _, cost in case.realised.values())
        oracles = sorted(key for key, (_, cost) in case.realised.items() if abs(cost - minimum) <= 1e-9)
        scores = [row for row in flagged if row["case"] == case_id]
        for choice in sorted({row["choice"] for row in scores}):
            rules = ", ".join(row["policy"] for row in scores if row["choice"] == choice)
            scored = next(row for row in scores if row["choice"] == choice)
            selected = losses[choice]
            value = float(selected.costs.total[0])
            regret = value - minimum
            if not np.isclose(regret, scored["costRegret"], atol=1e-8, rtol=0):
                raise RuntimeError(f"Outlier cost regret mismatch: {case_id}")
            prediction = next(row for row in predictions if row["case"] == case_id
                              and row["rule"] == scored["policy"] and row["confidence"] == .95)
            probabilities = model_tail(case, choice, regret, value, master)
            for best in oracles:
                alternative = losses[best]
                common = {"case": case_id, "rules": rules, "chosenOption": choice, "oracleOption": best}
                summaries.append({
                    **common, "family": case.labels["family"],
                    "chosenLabel": selected.option.label, "oracleLabel": alternative.option.label,
                    "chosenArrivalHours": float(selected.arrival[0]), "oracleArrivalHours": float(alternative.arrival[0]),
                    "chosenCostUsd": value, "oracleCostUsd": minimum, "observedRegretUsd": regret,
                    "realisedClosureHours": truth["closureHours"], "realisedBacklogDrainHours": truth["backlogDrainHours"],
                    "realisedFuelUsdPerTonne": fuel,
                    "chosenPredictiveVar95Usd": prediction["predictiveVarUsd"],
                    "chosenPredictiveCvar95Usd": prediction["predictiveCvar95Usd"], **probabilities,
                })
                a, b = selected.costs.components, alternative.costs.components
                delta = 0.0
                for key in sorted(a.keys() | b.keys()):
                    x, y = float(a.get(key, [0])[0]), float(b.get(key, [0])[0])
                    delta += x - y
                    components.append({
                        **common, "component": key, "chosenUsd": x, "oracleUsd": y, "differenceUsd": x - y,
                    })
                if abs(delta - regret) > 1e-8:
                    raise RuntimeError(f"Components do not sum to regret in {case_id}")
                chosen_cargo = {row.consignment_id: row for row in selected.consignments}
                oracle_cargo = {row.consignment_id: row for row in alternative.consignments}
                for shipment in case.study.consignments:
                    x, y = chosen_cargo[shipment.id], oracle_cargo[shipment.id]
                    terms = shipment.riskTerms
                    consignments.append({
                        **common, "consignment": shipment.id, "goodsClass": shipment.goodsClass,
                        "handlingClass": terms.handlingClass.value if terms.handlingClass else None,
                        "cifUsd": float(terms.cifValue.value.amount) if terms.cifValue else None,
                        "deadlineUtc": terms.deliveryDeadline.value.isoformat() if terms.deliveryDeadline else None,
                        "chosenTotalUsd": float(x.costs.total[0]), "oracleTotalUsd": float(y.costs.total[0]),
                        "differenceUsd": float(x.costs.total[0] - y.costs.total[0]),
                        "chosenSpoilage": bool(x.spoilage[0]) if x.spoilage is not None else None,
                        "oracleSpoilage": bool(y.spoilage[0]) if y.spoilage is not None else None,
                        "chosenOnTime": bool(x.on_time[0]) if x.on_time is not None else None,
                        "oracleOnTime": bool(y.on_time[0]) if y.on_time is not None else None,
                    })
    return summaries, components, consignments


def cvar_influence(rows, all_tails, remaining_tails, flagged_ids):
    tail_key = "realisedCostCvar95Usd"
    paired_rows = {r["policy"]: r for r in all_tails if r["domain"] == "cargo" and r["metric"] == tail_key}
    without = {r["policy"]: r for r in remaining_tails if r["metric"] == tail_key}
    for rule in paired_rows:
        own, _ = scoring.paired([r for r in rows if r["domain"] == "cargo" and r["policy"] == rule],
                               [r for r in rows if r["domain"] == "cargo" and r["policy"] == INCUMBENT])
        costs = np.array([r["cost"] for r in own])
        mass = .05 * len(own)
        full, reduced = paired_rows[rule]["estimate"], without[rule]["estimate"]
        for record in own:
            if record["case"] not in flagged_ids:
                continue
            value = record["cost"]
            tied = np.count_nonzero(abs(costs - value) <= 1e-9)
            above = np.count_nonzero(costs > value + 1e-9)
            weight = np.clip((mass - above) / tied, 0, 1) / mass
            contribution = float(weight * value)
            yield {
                "rule": rule, "case": record["case"], "pairedCases": len(own), "realisedTotalCostUsd": value,
                "weightInCvar": float(weight), "contributionUsd": contribution,
                "fractionOfCvar": contribution / full, "withCvar95Usd": full,
                "withoutCvar95Usd": reduced, "cvarDropUsd": full - reduced,
            }


def update_results(summary, components, shipments, influence, var, full, reduced, agreement, tail_results):
    path = ROOT / "docs/paper/RESULTS.md"
    text = path.read_text(encoding="utf-8")
    marker = next(line for line in text.splitlines() if line.startswith(
        ("R1 and R5 chose identical options", "R1, R2 with either fixed fallback")
    ))
    start, end = text.index(marker), text.index("\n\n### R2 on common cargo support")
    count = agreement["pairedCases"]
    text = text[:start] + (
        f"R1, R2 with either fixed fallback, and R5 chose identical options in **{count}/{count} cargo cases**. "
        "They represent one observed cost-objective result. R1 and R5 also agreed in all 190/190 vessel cases. "
        "The time-only contrast isolates the observed effect of changing the objective, and the hybrid gate "
        "added zero measured gain on these cases."
    ) + text[end:]
    start, end = text.index("### Realised cost tails"), text.index("### Preregistered R5 decision")
    flagged = ", ".join(sorted({row["case"] for row in summary}))
    body = tail_results(full)
    body += tail_results(reduced, f"Cargo cost tails excluding {flagged}", "e1-cost-tails-without-outlier")
    body += ["", "### Cargo worst-regret replay", "",
             (f"A single case, **{flagged}**, generated both maxima." if len({row["case"] for row in summary}) == 1
              else f"The maximum-regret case set is **{flagged}**."),
             "The reconstruction uses the original synthetic outcome. Ex-ante probabilities use the original "
             "predictive model with an extended scrambled Sobol sample. Each threshold is compared with its "
             "unrounded observed value.", "",
             "| Case and rules | Chosen → realised oracle | Chosen / oracle cost (USD) | Regret (USD) | P(regret ≥ observed) | P(total ≥ regret amount) | P(total ≥ realised total) |",
             "|---|---|---:|---:|---:|---:|---:|"]
    for row in summary:
        probabilities = " | ".join(
            f"{row[key + 'Probability']:.4%} ({row[key + 'Hits']:,}/{row['predictiveFutures']:,})"
            for key in ("modelRegretGeObserved", "modelTotalGeObservedRegret", "modelTotalGeRealisedTotal")
        )
        body.append(f"| {row['case']} · {row['rules']} | {row['chosenLabel']} → {row['oracleLabel']} | "
                    f"{row['chosenCostUsd']:,.2f} / {row['oracleCostUsd']:,.2f} | "
                    f"{row['observedRegretUsd']:,.2f} | {probabilities} |")
    body += ["", "| Consignment | Cargo | Chosen / oracle cost (USD) | Chosen − oracle (USD) |",
             "|---|---|---:|---:|"]
    for row in shipments:
        body.append(f"| {row['case']} / {row['consignment']} | {row['goodsClass']} | "
                    f"{row['chosenTotalUsd']:,.2f} / {row['oracleTotalUsd']:,.2f} | {row['differenceUsd']:+,.2f} |")
    body += ["", "| Largest component differences | Chosen − oracle (USD) |",
             "|---|---:|"]
    for row in sorted(components, key=lambda row: abs(row["differenceUsd"]), reverse=True)[:8]:
        body.append(f"| {row['component']} | {row['differenceUsd']:+,.2f} |")
    for row in summary:
        case_components = [item for item in components if all(item[key] == row[key]
                           for key in ("case", "chosenOption", "oracleOption"))]
        late = sum(item["differenceUsd"] for item in case_components if item["component"].endswith("/late_penalty"))
        fuel = sum(item["differenceUsd"] for item in case_components if item["component"] == "voyage/fuel")
        body += ["", f"For {row['case']}, additional late penalties contributed USD {late:,.2f} and fuel "
                 f"contributed USD {fuel:,.2f}. The selected option's realised total was USD "
                 f"{row['chosenCostUsd']:,.2f} and its predictive VaR95 was USD {row['chosenPredictiveVar95Usd']:,.2f}. "
                 "The regret threshold compares the chosen cost with a different option in the same future."]
    body += ["", "| Rule | Case share of realised CVaR95 | Weighted contribution (USD) | CVaR95 drop after exclusion (USD) |",
             "|---|---:|---:|---:|"]
    for row in (row for row in influence if row["rule"] in ("R3", "R4")):
        body.append(f"| {row['rule']} | {row['fractionOfCvar']:.2%} | {row['contributionUsd']:,.2f} | "
                    f"{row['cvarDropUsd']:,.2f} |")
    body += ["", "[Case and simulated hit counts](../../paper/tables/e1-worst-cargo-cases.csv) · "
             "[All components](../../paper/tables/e1-worst-cargo-components.csv) · "
             "[Consignment terms](../../paper/tables/e1-worst-cargo-consignments.csv) · "
             "[Cross-sectional CVaR influence](../../paper/tables/e1-worst-cargo-cvar-influence.csv)",
             "", "### Predictive VaR backtest on synthetic cargo", "",
             "Each test compares the realised total cost with the chosen option's own pre-outcome cost "
             "quantile. R2 fallbacks and time-only use the shared predictive cost model evaluated on their "
             "selected options. R3's predictive CVaR is an expected shortfall over modelled futures for "
             "one decision. The realised CVaR95 tables instead average the upper tail across cases using "
             "one observed synthetic cost per case.", "",
             "| Rule | VaR level | Exceedances / scored | Expected | Observed | Kupiec p | Mean exceedance (USD) |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for row in var:
        mean = row["meanExceedanceUsd"]
        body.append(f"| {row['rule']} | {row['confidence']:.0%} | {row['exceedances']}/{row['scored']} | "
                    f"{row['expectedExceedanceRate']:.0%} | {row['exceedanceRate']:.2%} | "
                    f"{row['kupiecPValue']:.4g} | " + (f"{mean:,.2f}" if mean is not None else "—") + " |")
    if all(row["kupiecPValue"] >= .05 for row in var):
        body += ["", "The Kupiec tests do not reject marginal coverage at the 5% test level on this "
                 "synthetic corpus. They do not establish conditional calibration or predictive CVaR calibration."]
    body += ["", "[VaR backtest summary](../../paper/tables/e1-cargo-var.csv) · "
             "[Per-case predictive and realised costs](../../paper/data/e1-cargo-var-cases.csv)", "", ""]
    path.write_text(text[:start] + "\n".join(body).lstrip("\n") + text[end:], encoding="utf-8", newline="\n")


def run(output, master, registration, table, tail_results):
    started = perf_counter()
    rows, score_hash, protocol_hash = read_frozen(output)
    cargo = {}
    for row in rows:
        if row["domain"] == "cargo":
            cargo.setdefault(row["case"], {})[row["policy"]] = row
    with_fallbacks = rows + scoring.cargo_r2_fallbacks(rows)
    paired = {}
    for row in with_fallbacks:
        if row["domain"] == "cargo":
            paired.setdefault(row["case"], {})[row["policy"]] = row
    agreement = cargo_choice_agreement(with_fallbacks)
    flagged = outliers(rows)
    ids = {row["case"] for row in flagged}
    replayed, studies, predictions = set(), {}, []
    for case, error in cases("test", "cargo", master):
        if error:
            continue
        replayed.add(case.id)
        if case.id in ids:
            studies[case.id] = case
        predictions.extend(predictive_rows(case, cargo[case.id], paired[case.id], master, registration["selected"]))
    if replayed != cargo.keys() or studies.keys() != ids:
        raise RuntimeError("The cargo replay did not match frozen case support")
    summary, components, shipments = breakdown(flagged, studies, master, predictions)
    var = list(var_summary(predictions))
    offered = registration["corpora"]["test"][1]
    headlines, intervals, _ = scoring.compare(rows, master, RESAMPLES, offered)
    ablation, ablation_pairs, _, mechanism = scoring.ablation(with_fallbacks, master, RESAMPLES, offered)
    full = scoring.cost_tail_comparisons(with_fallbacks, master, RESAMPLES)
    reduced = scoring.cost_tail_comparisons(with_fallbacks, master, RESAMPLES, domains=("cargo",), exclude=ids)
    influence = list(cvar_influence(with_fallbacks, full, reduced, ids))

    outputs = []
    for name, data in (
        ("e1-policy", headlines), ("e1-paired", intervals), ("e1-ablation", ablation),
        ("e1-ablation-paired", ablation_pairs), ("e1-mechanism-paired", mechanism),
        ("e1-cost-tails", full), ("e1-cost-tails-without-outlier", reduced), ("e1-cargo-var", var),
        ("e1-worst-cargo-cases", summary), ("e1-worst-cargo-components", components),
        ("e1-worst-cargo-consignments", shipments), ("e1-worst-cargo-cvar-influence", influence),
    ):
        path = table(output / "tables", name, data)
        outputs.extend([path, path.with_suffix(".tex")])
    outputs.append(table(output / "data", "e1-cargo-var-cases", predictions, latex=False))
    if output.resolve() == ROOT / "paper":
        update_results(summary, components, shipments, influence, var, full, reduced, agreement, tail_results)
    path = output / "RUN_MANIFEST.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["artifacts"].update({file.relative_to(output).as_posix(): sha256(canonical(file.read_bytes())).hexdigest()
                                  for file in outputs})
    manifest["cargoChoiceAgreement"] = agreement
    manifest["tailFollowup"] = {
        "frozenCommit": FROZEN, "registrationCommit": REGISTERED,
        "codeCommit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "protocolSha256": protocol_hash, "frozenScoresSha256": score_hash, "seed": master,
        "bootstrapResamples": RESAMPLES, "outlierCaseIds": sorted(ids), "varConfidence": list(ALPHAS),
        "worstReplayFutures": TAIL_SCRAMBLES * 2**TAIL_POWER,
        "seedDerivation": "[master, caseSeed, 930] offline tail; original [master, caseSeed, 1009] hidden outcome",
        "runtimeSeconds": perf_counter() - started,
    }
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    for row in summary:
        print(row)
    print(f"Tail follow-up finished in {manifest['tailFollowup']['runtimeSeconds']:.2f}s", flush=True)
