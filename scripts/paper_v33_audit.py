"""Audit the published cargo choice comparisons without replaying the model."""

import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon


ROOT = Path(__file__).resolve().parents[1] / "paper"


def audit():
    manifest_path = ROOT / "RUN_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    data = ROOT / "data/test-case-scores.csv"
    data_sha = hashlib.sha256(data.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if manifest["artifacts"]["data/test-case-scores.csv"] != data_sha:
        raise ValueError("The frozen case scores differ from the manifest")
    cargo = pd.read_csv(data, float_precision="round_trip").query("domain == 'cargo' and scored")
    policies = {policy: rows.set_index("case", verify_integrity=True).sort_index()
                for policy, rows in cargo.groupby("policy")}
    incumbent, time_only, r1 = (policies[p] for p in ("portwatch_robust", "time_only", "R1"))
    if not incumbent.index.equals(time_only.index) or not incumbent.index.equals(r1.index):
        raise ValueError("Cargo choices do not share matched support")
    n = len(incumbent)
    same_time = int(incumbent.choice.eq(time_only.choice).sum())
    changed = incumbent.choice.ne(r1.choice)
    time_delta = r1.hoursRegret - incumbent.hoursRegret
    cost_delta = r1.costRegret - incumbent.costRegret
    if not changed.equals(time_delta.ne(0)) or not changed.equals(cost_delta.ne(0)):
        raise ValueError("Changed choices and signed-rank support disagree")

    signed = pd.read_csv(ROOT / "tables/e1-signed-rank.csv").query("domain == 'cargo' and policy == 'R1'").set_index("regret")
    for metric, values in (("hours", time_delta), ("costUsd", cost_delta)):
        p_value = wilcoxon(values, zero_method="pratt", alternative="two-sided").pvalue
        np.testing.assert_allclose(p_value, signed.loc[metric, "pTwoSided"], rtol=1e-9, atol=0)
        if int(signed.loc[metric, "nonzeroPairs"]) != int(changed.sum()):
            raise ValueError("Published signed-rank count disagrees")

    def top_tail(rows):
        mass = n * .05
        ordered = rows.sort_values("cost", ascending=False)
        cutoff = ordered.cost.iloc[int(np.ceil(mass)) - 1]
        top = ordered[ordered.cost.ge(cutoff)].sort_index()
        n_strict = int(top.cost.gt(cutoff).sum())
        boundary_weight = (mass - n_strict) / (len(top) - n_strict)
        return top, boundary_weight

    top_inc, fraction = top_tail(incumbent)
    top_r1, r1_fraction = top_tail(r1)
    pd.testing.assert_frame_equal(top_inc[["cost", "choice"]], top_r1[["cost", "choice"]])
    np.testing.assert_allclose(fraction, r1_fraction)
    tail_cost = top_inc.cost
    weight = np.where(tail_cost > tail_cost.min(), 1.0, fraction)
    cvar = float(np.average(tail_cost, weights=weight))
    tails = pd.read_csv(ROOT / "tables/e1-cost-tails.csv").query(
        "domain == 'cargo' and metric == 'realisedCostCvar95Usd'").set_index("policy")
    np.testing.assert_allclose(tails.loc[["portwatch_robust", "R1"], "estimate"], cvar)

    records = {
        "cargoPairs": n,
        "timeOnlyIncumbentMatches": same_time,
        "r1ChangedChoices": int(changed.sum()),
        "timePositive": int(time_delta.gt(0).sum()),
        "timeNegative": int(time_delta.lt(0).sum()),
        "timeZero": int(time_delta.eq(0).sum()),
        "costPositive": int(cost_delta.gt(0).sum()),
        "costNegative": int(cost_delta.lt(0).sum()),
        "costZero": int(cost_delta.eq(0).sum()),
        "sharedTailCases": len(top_inc),
        "sharedTailKeepChoices": int(top_inc.choice.eq("keep_plan").sum()),
        "sharedTailCvarUsd": cvar,
    }
    out = ROOT / "tables/v33-cargo-verification.csv"
    with out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("metric", "value"))
        writer.writerows(records.items())
    manifest["artifacts"][out.relative_to(ROOT).as_posix()] = hashlib.sha256(out.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8", newline="\n")
    print(records)
    print("Shared tail case IDs:", ", ".join(top_inc.index))


if __name__ == "__main__":
    audit()
