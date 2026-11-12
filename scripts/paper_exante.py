"""Post-hoc audit of what the frozen Monte Carlo forecast before outcomes."""

from __future__ import annotations

import numpy as np

from scripts.paper_score import ci
from src.portwatch_os.decision.cargo_sampling import replicate_ci
from src.portwatch_os.decision.model import WAIT_FOR_MORE_INFORMATION
from src.portwatch_os.decision.paper_corpus import DOMAINS, INCUMBENT, POLICIES, TIME_PRICE, prepared

TOLERANCE = 1e-9


def _selected_regret(case, problem, policy, chosen, worlds, losses):
    recommendation = problem.recommendation
    if policy != INCUMBENT or recommendation is None or recommendation.kind != WAIT_FOR_MORE_INFORMATION:
        return losses.get(chosen)
    provisional = recommendation.provisional_option_id
    if not provisional:
        return losses.get(case.study.keepOptionId)
    information = (recommendation.robustness or {}).get("information") or {}
    refresh = float(information.get("reevaluateInHours") or 0)
    use_provisional = case.study.closure.startedHour + worlds.closure_hours > refresh
    keep, alternate = losses.get(case.study.keepOptionId), losses.get(provisional)
    if use_provisional.all():
        return alternate
    if not use_provisional.any():
        return keep
    if keep is None or alternate is None:
        return None
    return np.where(use_provisional, alternate, keep)


def _hindsight(case, models, worlds):
    keep_id = case.study.keepOptionId
    keep_real = case.realised[keep_id][0]
    best_real = min(values[0] for values in case.realised.values())
    winners = sorted(oid for oid, values in case.realised.items() if abs(values[0] - best_real) <= TOLERANCE)
    alternatives = {oid: models[keep_id].arrival - row.arrival for oid, row in models.items() if oid != keep_id}
    wins = {oid: delta > TOLERANCE for oid, delta in alternatives.items()}
    best_fixed = max(sorted(wins), key=lambda oid: wins[oid].mean(), default=None)
    any_win = np.logical_or.reduce(list(wins.values())) if wins else np.zeros(worlds.samples, dtype=bool)
    winner_win = [wins[oid] for oid in winners if oid in wins]
    fixed_expected = max((float(delta.mean()) for delta in alternatives.values()), default=None)
    output = {
        "case": case.id, "futures": worlds.samples, "scrambles": worlds.scrambles,
        "realisedTimeGainHours": keep_real - best_real, "realisedCostGainUsd": (keep_real - best_real) * TIME_PRICE,
        "hindsightWinners": " | ".join(winners),
        "hindsightWinnersModelled": len(winner_win), "modelledInterventions": len(wins),
        "bestFixedIntervention": models[best_fixed].option.label if best_fixed else None,
        "bestFixedExpectedSavingHours": fixed_expected,
    }
    for name, indicator in (("pAny", any_win), ("pFixed", wins.get(best_fixed)),
                            ("pHindsightWinner", np.logical_or.reduce(winner_win) if winner_win else None)):
        interval = replicate_ci(indicator, worlds.scrambles) if indicator is not None else None
        output.update({
            name: interval["estimate"] if interval else None,
            name + "Lower95": max(0.0, interval["lower95"]) if interval else None,
            name + "Upper95": min(1.0, interval["upper95"]) if interval else None,
        })
    return output


def diagnostic_case(case, problem, nominal, seed, smoke):
    rows, worlds, _ = prepared(case, seed, smoke=smoke)
    models = {row.option.id: row for row in rows}
    modelled_realised = {oid: outcome for oid, outcome in case.realised.items() if oid in models}
    result = []
    for objective, index, key in (("hours", 0, "hoursRegret"), ("USD", 1, "costRegret")):
        losses = {oid: row.arrival if index == 0 else row.costs.known_subtotal for oid, row in models.items()}
        comparable = all(value is not None for value in losses.values())
        if index == 1:
            comparable = comparable and all(row.costs.total is not None for row in models.values())
        oracle = np.minimum.reduce(list(losses.values())) if comparable else None
        aligned_min = min((outcome[index] for outcome in modelled_realised.values()), default=None)
        for row in nominal:
            chosen = row["choice"]
            selected = _selected_regret(case, problem, row["policy"], chosen, worlds, losses) if comparable else None
            actual = modelled_realised.get(chosen)
            result.append({
                "case": case.id, "domain": case.domain, "rule": row["policy"], "objective": objective,
                "modelExpectedRegret": float(np.mean(selected - oracle)) if selected is not None else None,
                "realisedRegret": row[key],
                "realisedRegretModelledOracle": max(0, actual[index] - aligned_min) if actual is not None else None,
                "choice": chosen, "modelledOptions": len(models), "realisedOptions": len(case.realised),
            })
    hindsight = (_hindsight(case, models, worlds) if case.domain == "vessel" and nominal[0]["actIsBest"] else None)
    return result, hindsight


def expected_comparisons(rows, seed, resamples, offered):
    summaries = []
    for domain_index, domain in enumerate(DOMAINS):
        for policy in POLICIES:
            for objective in ("hours", "USD"):
                subset = sorted((row for row in rows if (row["domain"], row["rule"], row["objective"])
                                 == (domain, policy, objective)), key=lambda row: row["case"])
                for key, oracle in (("realisedRegret", "full realised"), ("realisedRegretModelledOracle", "modelled options")):
                    pairs = [(row["modelExpectedRegret"], row[key]) for row in subset
                             if row["modelExpectedRegret"] is not None and row[key] is not None]
                    index = np.random.default_rng(np.random.SeedSequence([seed, 907, domain_index])).integers(
                        0, len(pairs), (resamples, len(pairs))
                    ) if pairs else None
                    model, realised = np.asarray(pairs).T if pairs else (None, None)
                    delta = realised - model if pairs else None
                    lower, upper = ci(delta[index].mean(axis=1)) if pairs else (None, None)
                    summaries.append({
                        "domain": domain, "rule": policy, "objective": objective, "realisedOracle": oracle,
                        "offered": offered, "modelScored": sum(row["modelExpectedRegret"] is not None for row in subset),
                        "realisedScored": sum(row[key] is not None for row in subset),
                        "pairedCases": len(pairs), "modelMeanRegret": float(model.mean()) if pairs else None,
                        "realisedMeanRegret": float(realised.mean()) if pairs else None,
                        "realisedMinusModel": float(delta.mean()) if pairs else None, "lower95": lower, "upper95": upper,
                    })
    return summaries
