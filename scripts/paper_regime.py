"""Preregistered causal HMM ablation on the frozen port-pressure panel."""

from __future__ import annotations

import argparse
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
from time import perf_counter

from hmmlearn.hmm import GaussianHMM
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix, diags, eye
from scipy.sparse.linalg import spsolve
from scipy.stats import norm
from sklearn.preprocessing import StandardScaler

from scripts import paper_e7_forecast as forecast
from scripts.paper_v3 import SEED, stable


ROOT = forecast.ROOT
PROTOCOL = "docs/FORECAST_PROTOCOL.md"
REGISTERED = "125311703b5f2e591960a6f62d4193b8cac971d3"
FROZEN = "f60046a"
STATE_COUNT = 3
BOOTSTRAPS = 10_000
BLOCK_LENGTH = 10


def committed(revision, path):
    return stable(subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT))


def verify(output, seed):
    if seed != SEED:
        raise ValueError("Use the preregistered seed")
    subprocess.check_call(["git", "merge-base", "--is-ancestor", REGISTERED, "HEAD"], cwd=ROOT)
    subprocess.check_call(["git", "diff", "--quiet", "HEAD", "--", "scripts", "src"], cwd=ROOT)
    if stable((ROOT / PROTOCOL).read_bytes()) != committed(REGISTERED, PROTOCOL):
        raise ValueError("Forecast preregistration changed")
    for name in ("data/e7-forecast-predictions.csv", "data/e7-forecast-metadata.json"):
        if stable((output / name).read_bytes()) != committed(FROZEN, f"paper/{name}"):
            raise ValueError(f"Frozen forecast artifact changed: {name}")
    if sha256(forecast.PANEL.read_bytes()).hexdigest() != forecast.PANEL_SHA:
        raise ValueError("Frozen forecasting panel changed")


def filtered(panel, emission_mean, emission_sd, start, transitions, scaler):
    frames = []
    for _, group in panel.groupby("port_id", sort=False):
        group = group.copy()
        pressure = scaler.transform(group[[forecast.TARGET]])[:, 0]
        densities = norm.pdf(pressure[:, None], emission_mean, emission_sd)
        posterior = start
        states = []
        for density in densities:
            weighted = posterior * density
            posterior = weighted / weighted.sum()
            states.append(posterior)
            posterior = posterior @ transitions
        states = np.array(states)
        labels = states.argmax(axis=1)
        run = np.cumsum(np.r_[True, labels[1:] != labels[:-1]])
        group["state"] = labels
        group["daysInState"] = pd.Series(run).groupby(run).cumcount().to_numpy() + 1
        group["run"] = run
        for state in range(STATE_COUNT):
            group[f"stateP{state}"] = states[:, state]
        frames.append(group)
    return pd.concat(frames, ignore_index=True)


def dwell_operator(train, transition):
    runs = []
    for _, group in train.groupby("port_id"):
        items = list(group.groupby("run"))
        for index, (_, run) in enumerate(items[1:], 1):
            runs.append((int(run.state.iloc[0]), len(run), index < len(items) - 1))
    hazards = []
    for state in range(STATE_COUNT):
        lengths = [(length, ended) for label, length, ended in runs if label == state]
        limit = max((length for length, _ in lengths), default=0)
        curve = [(1 + sum(length == age and ended for length, ended in lengths)) /
                 (2 + sum(length >= age for length, _ in lengths))
                 for age in range(1, limit + 1)]
        hazards.append(np.array([*curve, 1 - transition[state, state]]))
    counts = [len(curve) for curve in hazards]
    bases = np.r_[0, np.cumsum(counts)]
    labels = np.repeat(np.arange(STATE_COUNT), counts)
    indices, columns, weights = [], [], []
    for state, curve in enumerate(hazards):
        jump = transition[state].copy()
        jump[state] = 0
        jump /= jump.sum()
        for age, exit_risk in enumerate(curve):
            index = bases[state] + age
            indices.extend([index] * STATE_COUNT)
            columns.append(min(index + 1, bases[state + 1] - 1))
            weights.append(1 - exit_risk)
            for dest in range(STATE_COUNT):
                if dest != state:
                    columns.append(bases[dest])
                    weights.append(exit_risk * jump[dest])
    operator = csr_matrix((weights, (indices, columns)), shape=(len(labels), len(labels)))
    remaining = []
    for curve in hazards:
        expectation = [1 / curve[-1]]
        for exit_risk in reversed(curve[:-1]):
            expectation.append(1 + (1 - exit_risk) * expectation[-1])
        remaining.extend(reversed(expectation))
    return operator, labels, bases, np.array(remaining)


def regime_features(panel, seed):
    panel = panel.sort_values(["port_id", "date"]).reset_index(drop=True)
    if not panel.groupby("port_id").date.diff().dropna().eq(pd.Timedelta(days=1)).all():
        raise ValueError("The HMM expects uninterrupted daily sequences")
    train = panel[panel.date.le(forecast.TRAIN_END)]
    scaler = StandardScaler().fit(train[[forecast.TARGET]])
    hmm = GaussianHMM(n_components=STATE_COUNT, covariance_type="diag", n_iter=100,
                      tol=.001, random_state=seed)
    hmm.fit(scaler.transform(train[[forecast.TARGET]]), train.groupby("port_id").size().tolist())
    order = np.argsort(hmm.means_[:, 0])
    mean, sd = hmm.means_[order, 0], np.sqrt(hmm.covars_[order, 0, 0])
    transition = hmm.transmat_[np.ix_(order, order)]
    states = filtered(panel, mean, sd, hmm.startprob_[order], transition, scaler)
    operator, labels, bases, remaining = dwell_operator(states[states.date.le(forecast.TRAIN_END)], transition)
    state = states.state.to_numpy()
    ages = np.minimum(states.daysInState.to_numpy(), np.diff(bases)[state])
    age_index = bases[state] + ages - 1
    states["expectedRemainingDays"] = remaining[age_index]
    dense = operator.toarray()
    states["escalationRisk"] = (dense[age_index] * (labels[None, :] > state[:, None])).sum(axis=1)
    return states, (transition, operator, labels, bases, age_index, mean, sd, scaler), hmm.monitor_.iter


def fit_arm(train, calibration, test, columns):
    model = forecast.BaselineQuantileForecaster(quantiles=forecast.QUANTILES)
    model.fit(train, columns, [forecast.TARGET])
    _, calibration_bands = forecast.raw_predictions(model, calibration, columns)
    offsets = forecast.conformal_offsets(calibration, calibration_bands)
    medians, bands = forecast.raw_predictions(model, test, columns)
    predictions, _ = forecast.evaluate(test, medians, bands, offsets)
    return predictions, offsets


def block_weights(origins, seed):
    unique, codes = np.unique(origins, return_inverse=True)
    n = len(unique)
    rng = np.random.default_rng(np.random.SeedSequence([seed, 761]))
    starts = rng.integers(n, size=(BOOTSTRAPS, (n + BLOCK_LENGTH - 1) // BLOCK_LENGTH))
    draws = ((starts[..., None] + np.arange(BLOCK_LENGTH)) % n).reshape(BOOTSTRAPS, -1)[:, :n]
    weights = np.zeros((BOOTSTRAPS, n))
    np.add.at(weights, (np.arange(BOOTSTRAPS)[:, None], draws), 1)
    return weights, codes


def forecast_scores(base, regime, seed):
    weights, date_codes = block_weights(base.forecast_origin_date.to_numpy(), seed)
    leads = base.horizon_day.to_numpy()
    observed = base.observed.to_numpy()
    paired = []
    for lead in ["all", *range(1, forecast.HORIZON + 1)]:
        keep = np.ones(len(base), dtype=bool) if lead == "all" else leads == lead
        codes = date_codes[keep]
        size = weights.shape[1]
        denominators = weights @ np.bincount(codes, minlength=size)

        def contrast(variant, level, metric, left, right):
            diff = right[keep].astype(float) - left[keep].astype(float)
            numerators = weights @ np.bincount(codes, weights=diff, minlength=size)
            lower, upper = np.quantile(numerators[denominators > 0] / denominators[denominators > 0], [.025, .975])
            paired.append({
                "lead": lead, "variant": variant, "nominalPercent": level, "metric": metric,
                "rows": int(keep.sum()), "baseline": left[keep].mean(), "regime": right[keep].mean(),
                "delta": diff.mean(), "lower95": lower, "upper95": upper,
            })

        contrast("point", 0, "mae", np.abs(observed - base["median"].to_numpy()), np.abs(observed - regime["median"].to_numpy()))
        for variant, prefixes in (("raw", ("lo", "hi")), ("static", ("calLo", "calHi"))):
            for level in forecast.LEVELS:
                def measures(arm):
                    lo, hi = (arm[f"{prefix}{level}"].to_numpy() for prefix in prefixes)
                    width = hi - lo
                    miss = np.maximum(lo - observed, 0) + np.maximum(observed - hi, 0)
                    return ((lo <= observed) & (observed <= hi), width, width + 200 / (100 - level) * miss)

                for name, left, right in zip(("coverage", "width", "intervalScore"), measures(base), measures(regime)):
                    contrast(variant, level, name, left, right)
    return pd.DataFrame(paired)


def spell_skill(states, parameters, frozen):
    transition, operator, labels, bases, age_index, mean, sd, scaler = parameters
    state_cols = [f"stateP{i}" for i in range(STATE_COUNT)]
    rows, durations = [], []
    for port, group in states.groupby("port_id", sort=False):
        train = group[group.date.le(forecast.TRAIN_END)][forecast.TARGET]
        threshold = train.quantile(.9)
        limit = (threshold - scaler.mean_[0]) / scaler.scale_[0]
        above = norm.sf(limit, mean, sd)
        plain_end = np.linalg.solve(np.eye(STATE_COUNT) - transition * above, np.ones(STATE_COUNT))
        age_end = spsolve(eye(len(labels), format="csr") - operator @ diags(above[labels]), np.ones(len(labels)))
        allowed = frozen[frozen.port_id.eq(port)]
        eligible = set(allowed.forecast_origin_date)
        observed = group[forecast.TARGET].to_numpy() > threshold
        dates = group.date.tolist()
        by_date = dict(zip(dates, observed))
        posterior = group[state_cols].to_numpy()
        extended = np.zeros((len(group), len(labels)))
        extended[:, bases[:-1]] = posterior
        map_state = group.state.to_numpy()
        ordinary = bases[map_state]
        local_age = age_index[group.index]
        different = np.flatnonzero(local_age != ordinary)
        extended[different, ordinary[different]] = 0
        extended[different, local_age[different]] = posterior[different, map_state[different]]
        for lead in (1, 7):
            geometric = posterior @ np.linalg.matrix_power(transition, lead) @ above
            vector = above[labels]
            for _ in range(lead):
                vector = operator @ vector
            dwell = extended @ vector
            eligible_rows = set(allowed.loc[allowed.horizon_day.eq(lead), "forecast_origin_date"])
            for i, date in enumerate(dates):
                if date in eligible_rows:
                    rows.append({
                        "port": port, "origin": date, "lead": lead, "threshold": threshold,
                        "event": bool(by_date[date + pd.Timedelta(days=lead)]),
                        "persistence": .99 if observed[i] else .01,
                        "climatology": (train > threshold).mean(), "plainHMM": geometric[i], "dwellHMM": dwell[i],
                    })
        new_runs = np.flatnonzero(np.r_[True, observed[1:] != observed[:-1], True])
        for first, after in zip(new_runs[:-1], new_runs[1:]):
            if not observed[first]:
                continue
            origin = next((i for i in range(first, after) if dates[i] in eligible), None)
            if origin is None:
                continue
            censored = after == len(group)
            durations.append({
                "port": port, "origin": dates[origin], "threshold": threshold,
                "carryIn": dates[first] < forecast.TEST_START, "censored": censored,
                "observedDays": after - origin if not censored else np.nan,
                "knownAboveDays": after - origin,
                "plainHMM": posterior[origin] @ plain_end, "dwellHMM": extended[origin] @ age_end,
            })
    return pd.DataFrame(rows), pd.DataFrame(durations)


def diagnostic_summary(events, spells):
    skill, duration = [], []
    for lead, group in events.groupby("lead"):
        y = group.event.to_numpy().astype(int)
        for model in ("persistence", "climatology", "plainHMM", "dwellHMM"):
            p = group[model].clip(.01, .99).to_numpy()
            skill.append({"lead": lead, "model": model, "rows": len(y), "events": y.sum(),
                          "brier": ((p - y) ** 2).mean(), "logLoss": -(y * np.log(p) + (1-y) * np.log1p(-p)).mean()})
    for stratum, group in (("all", spells), ("carryIn", spells[spells.carryIn]), ("new", spells[~spells.carryIn])):
        completed = group[~group.censored]
        for model in ("plainHMM", "dwellHMM"):
            errors = completed[model] - completed.observedDays
            duration.append({"stratum": stratum, "model": model, "spells": len(group),
                             "completed": len(completed), "censored": int(group.censored.sum()),
                             "maeDays": errors.abs().mean(), "biasDays": errors.mean()})
    return pd.DataFrame(skill), pd.DataFrame(duration)


def run(output, seed):
    started = perf_counter()
    verify(output, seed)
    panel = pd.read_csv(forecast.PANEL, usecols=["port_id", "date", *forecast.SERIES], parse_dates=["date"])
    data = forecast.build_supervised(panel, horizon=forecast.HORIZON)
    states, params, iterations = regime_features(panel, seed)
    features = [f"stateP{i}" for i in range(STATE_COUNT)] + ["daysInState", "expectedRemainingDays", "escalationRisk"]
    frame = data.frame.merge(states[["port_id", "date", *features]].rename(columns={"date": "forecast_origin_date"}),
                             on=["port_id", "forecast_origin_date"], validate="many_to_one")
    origins, targets = frame.forecast_origin_date, frame.target_date
    train = frame[targets.le(forecast.TRAIN_END)]
    calibration = frame[origins.gt(forecast.TRAIN_END) & targets.lt(forecast.TEST_START)]
    test = frame[origins.ge(forecast.TEST_START)]
    base, base_offsets = fit_arm(train, calibration, test, data.feature_cols)
    frozen = pd.read_csv(output / "data/e7-forecast-predictions.csv",
                         parse_dates=["forecast_origin_date", "target_date"])
    if len(base) != 4260 or base[forecast.KEYS].duplicated().any():
        raise ValueError("Unexpected frozen test support")
    pd.testing.assert_frame_equal(base.reset_index(drop=True), frozen, check_exact=False, rtol=1e-10, atol=1e-10)
    arm, offsets = fit_arm(train, calibration, test, data.feature_cols + features)
    pd.testing.assert_frame_equal(base[forecast.KEYS], arm[forecast.KEYS])
    comparison = forecast_scores(base, arm, seed)
    events, spells = spell_skill(states, params, frozen)
    skill, duration = diagnostic_summary(events, spells)
    gate = comparison[(comparison.lead == "all") &
                      ((comparison.metric == "mae") | ((comparison.variant == "static") &
                       (comparison.nominalPercent == 80) & (comparison.metric == "intervalScore")))]
    assert len(gate) == 2
    artifacts = {
        "data/regime-forecast-predictions.csv": arm,
        "data/regime-origin-features.csv": states[["port_id", "date", *features]],
        "data/regime-exceedance-predictions.csv": events,
        "data/regime-spells.csv": spells,
        "tables/regime-ablation.csv": comparison,
        "tables/regime-conformal-offsets.csv": pd.concat([base_offsets.assign(arm="baseline"), offsets.assign(arm="regime")]),
        "tables/regime-skill.csv": skill,
        "tables/regime-duration.csv": duration,
    }
    manifest_path = output / "RUN_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for name, values in artifacts.items():
        values.to_csv(output / name, index=False, lineterminator="\n")
        manifest["artifacts"][name] = sha256((output / name).read_bytes()).hexdigest()
    manifest["regimeAblation"] = {
        "protocolCommit": REGISTERED, "protocolSha256": sha256(committed(REGISTERED, PROTOCOL)).hexdigest(),
        "baselineCommit": FROZEN, "codeCommit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "seed": seed, "blockDays": BLOCK_LENGTH, "resamples": BOOTSTRAPS, "trainPortDays": int(states.date.le(forecast.TRAIN_END).sum()),
        "trainRows": len(train), "calibrationRows": len(calibration), "testRows": len(test),
        "hmmIterations": iterations, "success": bool(gate.upper95.lt(0).all()),
        "seconds": perf_counter() - started,
        "dependencies": {name: version(name) for name in ("numpy", "pandas", "scipy", "hmmlearn", "scikit-learn")},
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(gate.to_string(index=False), skill.to_string(index=False), duration.to_string(index=False), sep="\n", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    run(args.output, args.seed)

