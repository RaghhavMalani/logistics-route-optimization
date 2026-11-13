"""Registered synthetic port-approach information-arm comparison."""
from __future__ import annotations

import csv
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np

from src.portwatch_os.decision.cargo_policy import RuleSettings, decide
from src.portwatch_os.decision.cargo_sampling import (
    DIMENSIONS, PortQuantiles, RiskOption, RiskStudy, map_futures, sample_losses, worlds_for,
)
from src.portwatch_os.decision.paper_corpus import CORPUS_OFFSET, PAPER_SEED, cargo_mix, sampling

ROOT = Path(__file__).resolve().parents[1]
REGISTRATION = "d4005d795a5b480abb35044a487cd9bfa75930e8"
FROZEN = "92567c527a424c57cc392bc86b175a9a7903299d"
GATE = "docs/DECISION_POLICY_GATE.md"
PREDICTIONS = "data/e7-forecast-predictions.csv"
METADATA = "data/e7-forecast-metadata.json"
PANEL = "data/research_release/research-5479e694ecfc40df/dataset.csv"
SPLITS = {"tuning": (1, 40), "validation": (1001, 100), "test": (5001, 200)}
PAIRS = (("CHENNAI", "KAMARAJAR"), ("COCHIN", "NEW_MANGALORE"),
         ("JNPT", "MORMUGAO"), ("PARADIP", "VIZAG"))
PAIRS += tuple((b, a) for a, b in PAIRS)
ANCHORS = {"all-major-port": 23.55, "container": 8.35}
ARMS = ("fallback", "base", "static", "oracle")
RULES = ("R1", "R3")
ACTIONS = ("keep", "slow", "speed", "divert")
METRICS = ("costMean", "costP90", "hoursMean", "hoursP90")
CONTRASTS = {
    "value-base": ("fallback", "base"), "value-static": ("fallback", "static"),
    "gap-base": ("base", "oracle"), "gap-static": ("static", "oracle"),
    "base-minus-static": ("base", "static"),
}
RESAMPLES, BLOCK_LENGTH = 10_000, 3
ORIGINS = tuple(date(2026, 8, 23) + timedelta(days=i) for i in range(38))


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def stable(payload):
    return payload.replace(b"\r\n", b"\n")


def freeze(output, seed):
    if seed != PAPER_SEED:
        raise ValueError("The preregistered seed is required")
    subprocess.check_call(["git", "merge-base", "--is-ancestor", REGISTRATION, "HEAD"], cwd=ROOT)
    subprocess.check_call(["git", "diff", "--quiet", "HEAD", "--", "scripts", "src"], cwd=ROOT)
    protocol = stable((ROOT / GATE).read_bytes())
    if stable(git("show", f"{REGISTRATION}:{GATE}")) != protocol:
        raise ValueError("The registered gate differs from the locked version")
    files = {relative: (output / relative, f"paper/{relative}") for relative in (PREDICTIONS, METADATA)}
    files[PANEL] = (ROOT / PANEL, PANEL)
    hashes = {}
    for key, (path, tracked) in files.items():
        actual = stable(path.read_bytes())
        if actual != stable(git("show", f"{FROZEN}:{tracked}")):
            raise ValueError(f"Frozen input changed: {tracked}")
        hashes[key] = sha256(actual).hexdigest()
    return sha256(protocol).hexdigest(), hashes


def rng(seed, *keys):
    return np.random.default_rng(np.random.SeedSequence([seed, *keys]))


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load_inputs(output):
    metadata = json.loads((output / METADATA).read_text(encoding="utf-8"))
    panel = {(row["port_id"], row["date"]): float(row["congestion_index"])
             for row in read_csv(ROOT / PANEL)}
    ports = {port for pair in PAIRS for port in pair}
    means = {port: float(np.mean([value for (site, day), value in panel.items()
                                if site == port and day <= metadata["trainTargetThrough"]]))
             for port in sorted(ports)}
    if any(not np.isfinite(value) or value <= 0 for value in means.values()):
        raise ValueError("Positive training-only means are required")
    rows = read_csv(output / PREDICTIONS)
    keys = ("port_id", "forecast_origin_date", "target_date", "horizon_day")
    lookup = {tuple(row[k] for k in keys): row for row in rows}
    if len(lookup) != metadata["testRows"] or len(lookup) != len(rows):
        raise ValueError("Expected unique frozen test forecast rows")
    # Check option support independently of the sampled port and duration.
    for origin in ORIGINS:
        for lead in (2, 3):
            day = (origin + timedelta(days=lead)).isoformat()
            for port in sorted(ports):
                record = lookup[port, origin.isoformat(), day, str(lead)]
                if float(record["observed"]) != panel[port, day]:
                    raise ValueError(f"Forecast truth does not match frozen panel: {port} {day}")
    return means, lookup, panel


def make_cases(split, seed, means, lookup, panel):
    first, count = SPLITS[split]
    order = rng(seed, 810, first).permutation(len(ORIGINS))
    strata = rng(seed, 812, first).permutation(count) < count // 2
    for index in range(count):
        case_seed = first + index + CORPUS_OFFSET
        origin = ORIGINS[int(order[index % len(order)])]
        at = datetime.combine(origin, time(hour=12), tzinfo=timezone.utc)
        assignment = rng(seed, case_seed, 811)
        port, alt = PAIRS[int(assignment.integers(len(PAIRS)))]
        keep = float(58 + 4 * int(assignment.integers(2)))
        archetype = "all-major-port" if strata[index] else "container"
        anchor = ANCHORS[archetype]
        cargo_seed = int(np.random.SeedSequence([seed, case_seed, 620]).generate_state(1)[0])
        cargo, family = cargo_mix(at, keep, cargo_seed)
        records, options = {}, []
        for action, hours, dest, distance, onward, extra in (
            ("keep", keep, port, 900, 0, 0), ("slow", keep + 8, port, 900, 0, 0),
            ("speed", keep - 8, port, 900, 0, 0), ("divert", keep + 4, alt, 920, 6, 1500),
        ):
            arrival = (at + timedelta(hours=hours)).date()
            lead = (arrival - origin).days
            forecast = lookup[dest, origin.isoformat(), arrival.isoformat(), str(lead)]
            actual = panel[dest, arrival.isoformat()]
            slope = anchor / means[dest]
            speed = distance / hours
            tonnes = 45 * hours / 60 * (speed / 15) ** 3
            records[action] = {
                "case": f"port-{first + index}", "caseSeed": case_seed, "origin": origin.isoformat(),
                "archetype": archetype, "family": family, "action": action, "port": dest,
                "target": arrival.isoformat(), "lead": lead, "sailingHours": hours,
                "onwardHours": onward, "fuelTonnes": tonnes, "fixedUsd": extra,
                "anchorHours": anchor, "trainingPressureMean": means[dest], "slope": slope,
                "pressure": actual, "waitHours": slope * float(np.clip(actual, 0, 100)),
                **{k: float(forecast[k]) for k in ("lo80", "median", "hi80", "calLo80", "calHi80")},
            }
            options.append(RiskOption(
                id=action, label=action, action=action, cleanDeliveryHours=hours + onward,
                areas=(), weatherExposure=0, handlingExposure=0, dwellHours=14,
                detentionHours=18, unpoweredHours=2, fuelTonnes=tonnes,
                fixedVoyageCost=extra, source="ASSUMPTION: synthetic port approach",
            ))
        study = RiskStudy(
            problemId=records["keep"]["case"], at=at, reportingCurrency="USD", keepOptionId="keep",
            plannedDeliveryHours=keep, options=tuple(options), consignments=cargo,
            closure={"medianHours": 0, "source": "No chokepoint closure"},
            handling={"kind": "TRIANGULAR", "minimum": 0, "mode": 0, "maximum": 0,
                      "declaration": "No handling delay"},
            fuel={"low": 450, "high": 650, "currency": "USD", "source": "Synthetic USD per tonne band"},
            scope="SYNTHETIC: port approach with pressure-linked berth wait",
        )
        yield study, records


def attach(option, record, arm):
    if arm == "fallback":
        return option
    if arm == "oracle":
        knots = (float(np.clip(record["pressure"], 0, 100)),) * 3
    else:
        fields = ("lo80", "median", "hi80") if arm == "base" else ("calLo80", "median", "calHi80")
        knots = tuple(record[key] for key in fields)
    slope = record["slope"]
    return option.model_copy(update={"port": PortQuantiles(
        congestion=knots, medianWaitHours=slope * knots[1], waitHoursPerIndexPoint=slope,
        source=f"{arm}: frozen port-date pressure and registered map",
    )})


def score_case(study, records, seed):
    case_seed = records["keep"]["caseSeed"]
    config = sampling(seed, case_seed)
    world = map_futures(study, worlds_for(config, config.maxPower))
    hidden = map_futures(study, rng(seed, case_seed, 1009).random((1, 1, DIMENSIONS)))
    oracle_options = [attach(option, records[option.id], "oracle") for option in study.options]
    for option in oracle_options:
        row = sample_losses(study, option, hidden)
        if row.costs.total is None:
            raise ValueError(f"Incomplete realised cost for {study.problemId}: {row.costs.unknown}")
        records[option.id].update(costUsd=float(row.costs.total[0]), deliveryHours=float(row.arrival[0]))
    best_cost = min(row["costUsd"] for row in records.values())
    best_hours = min(row["deliveryHours"] for row in records.values())
    scores = []
    for arm in ARMS:
        losses = [sample_losses(study, attach(option, records[option.id], arm), world)
                  for option in study.options]
        for rule in RULES:
            choice = decide(study, losses, world, RuleSettings(rule=rule, allowKnownSubtotal=False),
                            evaluate_wait=False)["optionId"]
            if choice is None:
                raise ValueError(f"Unexpected abstention {study.problemId} {arm} {rule}")
            actual = records[choice]
            scores.append({
                "case": study.problemId, "arrivalBlock": records["keep"]["target"],
                "archetype": actual["archetype"], "rule": rule, "arm": arm, "choice": choice,
                "costRegret": actual["costUsd"] - best_cost,
                "hoursRegret": actual["deliveryHours"] - best_hours,
            })
    return scores


def bootstrap_indices(arrivals, seed):
    dates = sorted(set(arrivals))
    groups = [np.flatnonzero(arrivals == day) for day in dates]
    draws = rng(seed, 813).integers(len(dates), size=(RESAMPLES, (len(dates) + BLOCK_LENGTH - 1) // BLOCK_LENGTH))
    indices = ((draws[..., None] + np.arange(BLOCK_LENGTH)) % len(dates)).reshape(RESAMPLES, -1)
    return dates, [np.concatenate([groups[i] for i in draw[:len(dates)]]) for draw in indices]


def statistics(samples):
    return np.stack((samples[..., 0].mean(axis=-1), np.quantile(samples[..., 0], .9, axis=-1),
                     samples[..., 1].mean(axis=-1), np.quantile(samples[..., 1], .9, axis=-1)), axis=-1)


def summarise(scores, seed):
    dates, draws = bootstrap_indices(np.array([r["arrivalBlock"] for r in scores
                                               if r["rule"] == "R1" and r["arm"] == "fallback"]), seed)
    levels, contrasts, choices = [], [], []
    for rule in RULES:
        arms = [[r for r in scores if r["rule"] == rule and r["arm"] == arm] for arm in ARMS]
        if any([r["case"] for r in rows] != [r["case"] for r in arms[0]] for rows in arms):
            raise ValueError("Unpaired case order")
        regret = np.array([[[r["costRegret"], r["hoursRegret"]] for r in rows] for rows in arms])
        observed = statistics(regret)
        sims = np.stack([statistics(regret[:, draw]) for draw in draws])
        for i, (arm, rows) in enumerate(zip(ARMS, arms, strict=True)):
            picked = [r["choice"] for r in rows]
            choices.append({"rule": rule, "arm": arm, **{a: picked.count(a) for a in ACTIONS},
                            "switchVsFallback": sum(a != b["choice"] for a, b in zip(picked, arms[0], strict=True)),
                            "switchVsBase": sum(a != b["choice"] for a, b in zip(picked, arms[1], strict=True))})
            low, high = np.quantile(sims[:, i, :], [.025, .975], axis=0)
            levels.extend({"rule": rule, "arm": arm, "metric": metric, "estimate": float(observed[i, j]),
                           "lower95": float(low[j]), "upper95": float(high[j])}
                          for j, metric in enumerate(METRICS))
        for contrast, (left, right) in CONTRASTS.items():
            i, j = ARMS.index(left), ARMS.index(right)
            low, high = np.quantile(sims[:, i, :] - sims[:, j, :], [.025, .975], axis=0)
            contrasts.extend({"rule": rule, "contrast": contrast, "metric": metric,
                              "estimate": float(observed[i, k] - observed[j, k]),
                              "lower95": float(low[k]), "upper95": float(high[k])}
                             for k, metric in enumerate(METRICS))
    return dates, levels, contrasts, choices


def run(output: Path, seed: int):
    protocol_hash, inputs = freeze(output, seed)
    path = output / "RUN_MANIFEST.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if "portForecastValue" in manifest:
        raise ValueError("Test results already recorded; use a clean output with frozen inputs to reproduce")
    started = perf_counter()
    means, forecasts, panel = load_inputs(output)
    scores, options = [], []
    for study, records in make_cases("test", seed, means, forecasts, panel):
        scores.extend(score_case(study, records, seed))
        options.extend(records.values())
    count = SPLITS["test"][1]
    if len(scores) != count * len(ARMS) * len(RULES) or len(options) != count * len(ACTIONS):
        raise ValueError("Incomplete common test support")
    dates, levels, contrasts, choices = summarise(scores, seed)
    primary = next(r for r in contrasts if (r["rule"], r["contrast"], r["metric"]) ==
                   ("R1", "value-static", "costMean"))
    ports = sorted({r["port"] for r in options})
    settings = [
        {"parameter": key, "value": value} for key, value in (
            ("cases", count), ("arrivalDates", len(dates)), ("ports", len(ports)),
            ("allMajorHours", ANCHORS["all-major-port"]), ("containerHours", ANCHORS["container"]),
            ("resamples", RESAMPLES), ("blockLength", BLOCK_LENGTH), ("confidencePercent", 95),
        )
    ]
    outputs = {
        "data/port-value-options.csv": options, "data/port-value-scores.csv": scores,
        "tables/port-value-levels.csv": levels, "tables/port-value-contrasts.csv": contrasts,
        "tables/port-value-choices.csv": choices, "tables/port-value-settings.csv": settings,
    }
    hashes = {}
    for relative, rows in outputs.items():
        result = output / relative
        write_csv(result, rows)
        hashes[relative] = sha256(result.read_bytes()).hexdigest()
    manifest["portForecastValue"] = {
        "preregistrationCommit": REGISTRATION, "protocolSha256": protocol_hash, "frozenCommit": FROZEN,
        "codeCommit": git("rev-parse", "HEAD").decode().strip(), "seed": seed, "splits": SPLITS,
        "evaluatedSplit": "test", "cases": count, "ports": ports, "arrivalBlocks": dates,
        "forecastOriginFirst": ORIGINS[0].isoformat(), "forecastOriginLast": ORIGINS[-1].isoformat(),
        "waitAnchorsHours": ANCHORS, "portTrainingMeans": means, "bootstrapResamples": RESAMPLES,
        "arrivalBlockLength": BLOCK_LENGTH, "futuresPerCase": 2048, "frozenInputHashesLF": inputs,
        "dependencies": {name: version(name) for name in ("numpy", "scipy", "pydantic")},
        "primary": primary, "primaryPassed": primary["lower95"] > 0,
        "runtimeSeconds": perf_counter() - started, "outputs": hashes,
    }
    manifest["artifacts"].update(hashes)
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"Port-approach test: {count} cases, {len(dates)} arrival dates; primary {primary}", flush=True)
