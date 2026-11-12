"""Monthly, past-only recalibration of the frozen E7 quantile forecasts."""

from __future__ import annotations

from hashlib import sha256

import numpy as np
import pandas as pd

from scripts import paper_e7_forecast as e7


WINDOW_DAYS = 48


def apply_offsets(frame, median, bands, offsets):
    corrected = {}
    for level, (lower, upper) in bands.items():
        by_lead = offsets[offsets.nominalPercent == level].set_index("horizon")["offset"]
        adjustment = frame["horizon_day"].map(by_lead).to_numpy()
        corrected[level] = (lower - adjustment, upper + adjustment)
    return e7.nested_bands(median, corrected)


def rolling(frame, median, bands, static_offsets):
    test = frame["forecast_origin_date"] >= e7.TEST_START
    test_origins = frame.loc[test, "forecast_origin_date"]
    months = test_origins.dt.to_period("M")
    forecast = frame.loc[test, e7.KEYS].copy()
    history = []
    for month in months.unique().sort_values():
        cutoff = max(month.start_time, e7.TEST_START)
        origins, targets = frame["forecast_origin_date"], frame["target_date"]
        past = (origins >= cutoff - pd.Timedelta(days=WINDOW_DAYS)) & (targets < cutoff)
        if cutoff == e7.TEST_START:
            offsets = static_offsets
        else:
            training_bands = {level: (lo[past], hi[past]) for level, (lo, hi) in bands.items()}
            offsets = e7.conformal_offsets(frame.loc[past], training_bands)
        history.append(offsets.assign(
            appliedFrom=cutoff.date().isoformat(),
            oldestOrigin=origins[past].min().date().isoformat(),
            newestTarget=targets[past].max().date().isoformat(),
        ))
        current = test & (origins.dt.to_period("M") == month)
        raw = {level: (lo[current], hi[current]) for level, (lo, hi) in bands.items()}
        adjusted = apply_offsets(frame.loc[current], median[current], raw, offsets)
        for level, (lo, hi) in adjusted.items():
            forecast.loc[current, f"rollLo{level}"] = lo
            forecast.loc[current, f"rollHi{level}"] = hi
    return forecast, pd.concat(history, ignore_index=True)


def metrics(frame, bands, variant):
    target = frame["observed"].to_numpy()
    leads = frame["horizon_day"].to_numpy()
    groups = [("all", np.ones(len(frame), dtype=bool))]
    groups += [(str(lead), leads == lead) for lead in range(1, e7.HORIZON + 1)]
    for level, (lo, hi) in bands.items():
        alpha = 1 - level / 100
        covered = (lo <= target) & (target <= hi)
        width = hi - lo
        distance = np.maximum(lo - target, 0) + np.maximum(target - hi, 0)
        interval_score = width + 2 / alpha * distance
        for lead, mask in groups:
            yield {
                "variant": variant, "lead": lead, "nominalPercent": level, "rows": int(mask.sum()),
                "coverage": covered[mask].mean(), "meanWidth": width[mask].mean(),
                "meanIntervalScore": interval_score[mask].mean(),
            }


def run(output):
    if sha256(e7.PANEL.read_bytes()).hexdigest() != e7.PANEL_SHA:
        raise ValueError("Frozen forecast panel checksum mismatch")
    panel = pd.read_csv(e7.PANEL, usecols=["port_id", "date", *e7.SERIES], parse_dates=["date"])
    data = e7.build_supervised(panel, horizon=e7.HORIZON)
    train = data.frame[data.frame.target_date <= e7.TRAIN_END]
    frame = data.frame[data.frame.forecast_origin_date > e7.TRAIN_END].reset_index(drop=True)
    model = e7.BaselineQuantileForecaster(quantiles=e7.QUANTILES).fit(train, data.feature_cols, [e7.TARGET])
    median, bands = e7.raw_predictions(model, frame, data.feature_cols)
    cal = frame.target_date < e7.TEST_START
    test = frame.forecast_origin_date >= e7.TEST_START
    cal_bands = {level: (lo[cal], hi[cal]) for level, (lo, hi) in bands.items()}
    test_bands = {level: (lo[test], hi[test]) for level, (lo, hi) in bands.items()}
    static_offsets = e7.conformal_offsets(frame[cal], cal_bands)
    frozen = pd.read_csv(output / "data/e7-forecast-predictions.csv",
                         parse_dates=["forecast_origin_date", "target_date"])
    refit, _ = e7.evaluate(frame[test], median[test], test_bands, static_offsets)
    pd.testing.assert_frame_equal(refit.reset_index(drop=True), frozen,
                                  check_exact=False, rtol=1e-10, atol=1e-10)

    rolling_pred, offsets = rolling(frame, median, bands, static_offsets)
    all_test = refit.merge(rolling_pred, on=e7.KEYS, validate="one_to_one")
    names = {"base": ("lo", "hi"), "static": ("calLo", "calHi"), "rolling": ("rollLo", "rollHi")}
    results = []
    for variant, (lo, hi) in names.items():
        variant_bands = {level: (all_test[f"{lo}{level}"], all_test[f"{hi}{level}"]) for level in e7.LEVELS}
        results.extend(metrics(all_test, variant_bands, variant))
    calibration = frame.loc[cal, e7.KEYS].assign(observed=frame.loc[cal, f"y_{e7.TARGET}"])
    shift = list(metrics(calibration, cal_bands, "calibration")) + list(metrics(all_test, test_bands, "test"))
    offsets.to_csv(output / "tables/v3-rolling-offsets.csv", index=False, lineterminator="\n")
    all_test[e7.KEYS + [col for col in all_test if col.startswith("roll")]].to_csv(
        output / "data/v3-rolling-predictions.csv", index=False, lineterminator="\n",
    )
    pd.DataFrame(shift).to_csv(output / "tables/v3-forecast-shift.csv", index=False, lineterminator="\n")
    forecast_metrics = pd.DataFrame(results)
    forecast_metrics.to_csv(output / "tables/v3-forecast-intervals.csv", index=False, lineterminator="\n")
    print(forecast_metrics[forecast_metrics.lead == "all"].to_string(index=False), flush=True)
