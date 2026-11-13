"""Decompose the frozen forecast stress grid without introducing new cells."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd

from scripts.paper_e7 import WAIT_MEDIAN, WAIT_SLOPE
from scripts.paper_v3 import SEED, stable
from scripts.paper_v3_decisions import GRID_RULES, choose, pressure_study
from src.portwatch_os.decision.cargo_risk import cvar
from src.portwatch_os.decision.cargo_sampling import map_futures, sample_losses, worlds_for
from src.portwatch_os.decision.paper_corpus import cases, sampling


ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
CASE_ARTIFACT = "data/v31-wait-mechanism-options.csv"
TABLE_ARTIFACT = "tables/v31-wait-mechanism.csv"


def diagnostic(case, forecast, grid, settings):
    config = sampling(SEED, case.labels["caseSeed"])
    world = map_futures(case.study, worlds_for(config, config.maxPower))
    no_wait = {
        option.id: sample_losses(
            case.study, option.model_copy(update={"berthExposure": 0}), world
        ).costs.total
        for option in case.study.options
    }
    reference = {}
    reference_raw = reference_floor = None
    for (k, m), cell in grid.groupby(["k", "m"], sort=True):
        scenario, (lower, median, upper) = pressure_study(
            case.study, forecast, calibrated=True, k=k, m=m
        )
        pressure = np.interp(world.uniforms[:, 2], [0, .1, .5, .9, 1],
                             [lower, lower, median, upper, upper])
        raw = WAIT_MEDIAN + m * WAIT_SLOPE * (pressure - median)
        floor = np.maximum(-raw, 0).mean()
        if (k, m) == (1, 1):
            reference_raw, reference_floor = raw.mean(), floor
        losses = [sample_losses(scenario, option, world) for option in scenario.options]
        if choose(scenario, losses, world, GRID_RULES, settings) != dict(zip(cell.rule, cell.choice)):
            raise ValueError(f"Frozen stress choices changed: {case.id}, {k}, {m}")
        for loss in losses:
            if loss.option.berthExposure <= 0:
                continue
            option = loss.option.id
            without_wait = no_wait[option]
            attributed = loss.costs.total - without_wait
            # Compare the upper tail of the wait-attributed cost itself and
            # the marginal effect of wait on the total-cost objective R3 uses.
            values = np.array([
                attributed.mean(),
                cvar(attributed),
                cvar(loss.costs.total) - cvar(without_wait),
            ])
            if (k, m) == (1, 1):
                reference[option] = values
            delta = values - reference[option]
            yield {
                "case": case.id, "option": option, "k": k, "m": m,
                "meanWaitDeltaUsd": delta[0], "tailWaitDeltaUsd": delta[1],
                "totalCvarWaitDeltaUsd": delta[2],
                "rawWaitDeltaHours": raw.mean() - reference_raw,
                "floorCorrectionDeltaHours": floor - reference_floor,
            }


def main():
    manifest_path = PAPER / "RUN_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    frozen_paths = ("data/v3-stress-cases.csv", "data/e7-cargo-pairs.csv")
    for name in frozen_paths:
        if sha256(stable((PAPER / name).read_bytes())).hexdigest() != manifest["artifacts"][name]:
            raise ValueError(f"Frozen input hash mismatch: {name}")
    grid = pd.read_csv(PAPER / frozen_paths[0])
    forecasts = pd.read_csv(PAPER / frozen_paths[1]).query("rule == 'R1'").set_index("case")
    records = []
    for case, _ in cases("test", "cargo", SEED):
        if case and case.id in forecasts.index:
            records.extend(diagnostic(case, forecasts.loc[case.id],
                                      grid[grid.case == case.id], manifest["selected"]))
    frame = pd.DataFrame(records)
    sizes = frame.groupby(["k", "m"]).size()
    if len(sizes) != 15 or sizes.nunique() != 1:
        raise ValueError("The diagnostic did not recover the matched grid")

    summary = []
    columns = ("meanWaitDeltaUsd", "tailWaitDeltaUsd", "totalCvarWaitDeltaUsd")
    for (k, m), cell in frame.groupby(["k", "m"]):
        row = {"k": k, "m": m, "options": len(cell)}
        for column in columns:
            metric = column.removesuffix("Usd")
            row[metric + "MeanUsd"] = cell[column].mean()
            row[metric + "MedianAbsUsd"] = cell[column].abs().median()
            row[metric + "P90AbsUsd"] = cell[column].abs().quantile(.9)
        case_wait = cell.drop_duplicates("case")
        row["rawWaitDeltaMeanHours"] = case_wait.rawWaitDeltaHours.mean()
        row["floorCorrectionDeltaMeanHours"] = case_wait.floorCorrectionDeltaHours.mean()
        row["flooredWaitDeltaMeanHours"] = (
            row["rawWaitDeltaMeanHours"] + row["floorCorrectionDeltaMeanHours"]
        )
        summary.append(row)

    for name, values in ((CASE_ARTIFACT, frame), (TABLE_ARTIFACT, pd.DataFrame(summary))):
        path = PAPER / name
        values.to_csv(path, index=False, lineterminator="\n")
        manifest["artifacts"][name] = sha256(path.read_bytes()).hexdigest()
    manifest["v31"] = {
        "seed": SEED,
        "baseCommit": "f60046a",
        "design": "Frozen v3 stress cells and uniforms, repriced with berth exposure set to zero",
        "script": "scripts/paper_v31_wait.py",
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

