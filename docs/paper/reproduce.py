"""Reproduce the paper's restricted-feature comparison on the frozen panel.

Run from the repository root using the dependencies in the release bundle.
"""

import argparse
import hashlib
from pathlib import Path

import pandas as pd

from src.evaluation.model_benchmark import run_benchmark


RELEASE = Path("data/research_release/research-5479e694ecfc40df")
DATASET_SHA256 = "e30f3dffefcc68bbe89b47476121e74bfd229505fa3c69b8d4cc79861ec23703"
TRAFFIC_COLUMNS = ["congestion_index", "delay_hours", "throughput"]
WEATHER_COLUMNS = ["WxImpactIndex", "wind_risk", "rain_risk", "wave_risk", "storm_risk"]
KEYS = ["port_id", "date"]
WEATHER_LAG_DAYS = 7


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    dataset = RELEASE / "dataset.csv"
    if hashlib.sha256(dataset.read_bytes()).hexdigest() != DATASET_SHA256:
        raise ValueError(f"Frozen panel checksum mismatch: {dataset}")
    panel = pd.read_csv(dataset, parse_dates=["date"])

    # Check the archived field against the following five dates of reanalysis.
    wx_by_date = panel.set_index(KEYS)["WxImpactIndex"]
    next_days = pd.concat(
        [
            panel[KEYS].assign(date=panel["date"] + pd.Timedelta(days=day))
            .set_index(KEYS).index.map(wx_by_date).to_series(index=panel.index)
            for day in range(1, 6)
        ],
        axis=1,
    )
    complete = next_days.notna().all(axis=1)
    matches = (panel["weather_forward_load"] - next_days.mean(axis=1)).abs() <= 0.0001
    print(f"Archived forward-weather matches on complete windows: {(matches & complete).sum()}/{complete.sum()}")

    # Move weather values to the earliest origin permitted by this sensitivity
    # assumption. The benchmark performs its normal per-fold training afterward.
    lagged_weather = panel[KEYS + WEATHER_COLUMNS].assign(
        date=panel["date"] + pd.Timedelta(days=WEATHER_LAG_DAYS)
    )
    restricted = panel[KEYS + TRAFFIC_COLUMNS].merge(
        lagged_weather, on=KEYS, how="left", validate="one_to_one"
    )
    result = run_benchmark(
        restricted, horizon=10, n_folds=5, include_tft=False,
        include_ablations=True, output_dir=args.output,
    )
    if "summary" not in result:
        raise RuntimeError(f"Benchmark failed: {result}")
    print(result["summary"])


if __name__ == "__main__":
    main()
