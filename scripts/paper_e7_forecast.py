"""Frozen split-conformal experiment. Run via paper_experiments.py --e7."""

from __future__ import annotations

import argparse
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.forecasting.forecast_runner import BaselineQuantileForecaster
from src.forecasting.tft_dataset import build_supervised


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "data/research_release/research-5479e694ecfc40df/dataset.csv"
PANEL_SHA = "e30f3dffefcc68bbe89b47476121e74bfd229505fa3c69b8d4cc79861ec23703"
TARGET = "congestion_index"
SERIES = [TARGET, "delay_hours", "throughput"]
KEYS = ["port_id", "forecast_origin_date", "target_date", "horizon_day"]
HORIZON = 10
TRAIN_END = pd.Timestamp("2026-07-05")
TEST_START = pd.Timestamp("2026-08-23")
LEVELS = {50: (.25, .75), 80: (.10, .90), 90: (.05, .95)}
QUANTILES = [.05, .10, .25, .50, .75, .90, .95]


def nested_bands(median, endpoints):
    lower, upper = median, median
    nested = {}
    for level, (lo, hi) in endpoints.items():
        lower = np.clip(np.minimum(lower, lo), 0, 100)
        upper = np.clip(np.maximum(upper, hi), 0, 100)
        nested[level] = (lower, upper)
    return nested


def raw_predictions(model, frame, features):
    matrix = frame[features].to_numpy(dtype=float)
    anchor = frame[f"{TARGET}_now"].to_numpy(dtype=float)
    predictions = {q: model.models[f"{TARGET}|{q}"].predict(matrix) + anchor for q in QUANTILES}
    median = np.clip(predictions[.5], 0, 100)
    bands = nested_bands(median, {
        level: (predictions[lo], predictions[hi]) for level, (lo, hi) in LEVELS.items()
    })
    return median, bands


def conformal_offsets(frame, bands):
    y = frame[f"y_{TARGET}"].to_numpy()
    horizon = frame["horizon_day"].to_numpy()
    rows = []
    for day in range(1, HORIZON + 1):
        mask = horizon == day
        n = int(mask.sum())
        for level, (lo, hi) in bands.items():
            scores = np.maximum(np.maximum(lo[mask] - y[mask], y[mask] - hi[mask]), 0)
            # Exact integer ceiling for the finite-sample rank.
            rank = ((n + 1) * level + 99) // 100
            if not 1 <= rank <= n:
                raise ValueError(f"Insufficient calibration rows for day {day}, level {level}")
            rows.append({
                "horizon": day, "nominalPercent": level, "calibrationRows": n, "rank": rank,
                "offset": float(np.partition(scores, rank - 1)[rank - 1]),
            })
    return pd.DataFrame(rows)


def evaluate(test, median, bands, offsets):
    days = test["horizon_day"]
    calibrated = {}
    for level, (lo, hi) in bands.items():
        per_horizon = offsets.loc[offsets.nominalPercent == level].set_index("horizon")["offset"]
        correction = days.map(per_horizon).to_numpy()
        calibrated[level] = (lo - correction, hi + correction)
    calibrated = nested_bands(median, calibrated)
    prediction = test[KEYS].assign(observed=test[f"y_{TARGET}"], median=median)
    y = prediction["observed"].to_numpy()
    groups = [("all", np.ones(len(test), dtype=bool))]
    groups += [(str(day), days.to_numpy() == day) for day in range(1, HORIZON + 1)]
    rows = []
    for level, (lo, hi) in bands.items():
        after_lo, after_hi = calibrated[level]
        prediction[f"lo{level}"], prediction[f"hi{level}"] = lo, hi
        prediction[f"calLo{level}"], prediction[f"calHi{level}"] = after_lo, after_hi
        for group, keep in groups:
            rows.append({
                "horizon": group, "nominalPercent": level, "testRows": int(keep.sum()),
                "coverageBefore": float(((lo <= y) & (y <= hi))[keep].mean()),
                "coverageAfter": float(((after_lo <= y) & (y <= after_hi))[keep].mean()),
                "meanWidthBefore": float((hi - lo)[keep].mean()),
                "meanWidthAfter": float((after_hi - after_lo)[keep].mean()),
                "medianMae": float(np.abs(y - median)[keep].mean()),
            })
    return prediction, pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if sha256(PANEL.read_bytes()).hexdigest() != PANEL_SHA:
        raise ValueError("Frozen forecasting panel checksum mismatch")
    panel = pd.read_csv(PANEL, usecols=["port_id", "date", *SERIES], parse_dates=["date"])
    data = build_supervised(panel, horizon=HORIZON)
    origins, targets = data.frame["forecast_origin_date"], data.frame["target_date"]
    train = data.frame.loc[targets <= TRAIN_END]
    calibration = data.frame.loc[(origins > TRAIN_END) & (targets < TEST_START)]
    test = data.frame.loc[origins >= TEST_START]
    if not len(calibration) or len(test) != 4260 or test[KEYS].duplicated().any():
        raise ValueError("Unexpected calibration or reporting support")
    model = BaselineQuantileForecaster(quantiles=QUANTILES).fit(train, data.feature_cols, [TARGET])
    _, validation_bands = raw_predictions(model, calibration, data.feature_cols)
    offsets = conformal_offsets(calibration, validation_bands)
    test_median, test_bands = raw_predictions(model, test, data.feature_cols)
    predictions, coverage = evaluate(test, test_median, test_bands, offsets)
    offsets.to_csv(args.output / "tables/e7-conformal-offsets.csv", index=False)
    coverage.to_csv(args.output / "tables/e7-coverage.csv", index=False)
    predictions.to_csv(args.output / "data/e7-forecast-predictions.csv", index=False)
    metadata = {
        "panelSha256": PANEL_SHA, "ports": panel.port_id.nunique(), "panelRows": len(panel),
        "panelStart": panel.date.min().date().isoformat(), "panelEnd": panel.date.max().date().isoformat(),
        "trainTargetThrough": TRAIN_END.date().isoformat(), "trainRows": len(train),
        "calibrationOriginFrom": calibration.forecast_origin_date.min().date().isoformat(),
        "calibrationTargetThrough": calibration.target_date.max().date().isoformat(),
        "calibrationRows": len(calibration), "testOriginFrom": TEST_START.date().isoformat(),
        "testOriginThrough": test.forecast_origin_date.max().date().isoformat(),
        "testTargetThrough": test.target_date.max().date().isoformat(), "testRows": len(test),
        "horizonDays": HORIZON, "quantiles": QUANTILES,
        "dependencies": {name: version(name) for name in ("numpy", "pandas", "scikit-learn")},
    }
    (args.output / "data/e7-forecast-metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    print(coverage.loc[coverage.horizon == "all"].to_string(index=False), flush=True)


if __name__ == "__main__":
    main()
