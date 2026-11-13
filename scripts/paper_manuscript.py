"""Build the compact vector figures and derived evidence used by paper.tex."""

from __future__ import annotations

import csv
from hashlib import sha256
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import NullFormatter, ScalarFormatter
import numpy as np
import pandas as pd

from scripts.paper_figures import FIXED_DATE, PALETTE


PAPER = Path(__file__).resolve().parents[1] / "paper"
TABLES, FIGURES = PAPER / "tables", PAPER / "figures"


def read(name):
    return pd.read_csv(TABLES / f"{name}.csv")


def save(fig, folder, stem):
    metadata = {"CreationDate": FIXED_DATE, "ModDate": FIXED_DATE}
    fig.savefig(folder / f"{stem}.pdf", bbox_inches="tight", metadata=metadata)
    plt.close(fig)


def architecture():
    fig, ax = plt.subplots(figsize=(3.5, 2.38), layout="constrained")
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    stages = (
        ("Source receipts and freshness", "Implemented: satellite-AIS aggregates, source specialists", "#eef4f7"),
        ("Port-pressure forecasts", "Evaluated: GBM, conformal, HMM features · Implemented: TFT", "#e9f3ec"),
        ("Cargo Monte Carlo and rule comparison", "Evaluated: cost model, rules, incumbent · Implemented: WAIT", "#e9f3ec"),
        ("Company → Port → Vessel review", "Port twin: berth Q-learning evaluated in simulation", "#eef4f7"),
        ("Future work", "Proposed: scene detection, HMM sampler, voyage RL", "#f5f1e9"),
    )
    for i, (title, detail, color) in enumerate(stages):
        y = .84 - i * .205
        box = FancyBboxPatch((.025, y), .95, .15, boxstyle="round,pad=0.006,rounding_size=.021",
                             facecolor=color, edgecolor=PALETTE[0], linewidth=.75)
        ax.add_patch(box)
        ax.text(.5, y + .105, title, ha="center", va="center", fontsize=8.6, fontweight="bold")
        ax.text(.5, y + .045, detail, ha="center", va="center", fontsize=6.65)
        if i < 3:
            ax.annotate("", xy=(.5, y - .043), xytext=(.5, y - .007),
                        arrowprops={"arrowstyle": "->", "linewidth": .8, "color": PALETTE[0]})
    save(fig, FIGURES, "manuscript-architecture")


def horizon_mae():
    data = read("forecast-v1-horizons")
    labels = {
        "GBM history + calendar": "GBM history + calendar",
        "GBM quantile": "GBM + lagged weather",
        "Naive persistence": "Persistence",
    }
    fig, ax = plt.subplots(figsize=(3.5, 2.04), layout="constrained")
    for (name, label), color, marker, style in zip(labels.items(), PALETTE, ("o", "^", "s"), ("-", ":", "--")):
        block = data[data.model == name]
        ax.plot(block.horizon_day, block.mae, marker=marker, linestyle=style, label=label,
                color=color, ms=3, linewidth=1.25)
    ax.set(xlabel="Forecast lead (days)", ylabel="MAE (index points)", xticks=[1, 2, 4, 6, 8, 10])
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    ax.grid(axis="y", alpha=.22)
    save(fig, FIGURES, "manuscript-forecast-mae")


def pareto():
    data = read("e1-pareto")
    data = data[(data.domain == "cargo") & (data.support == "fallbacks")].set_index("policy")
    fig, ax = plt.subplots(figsize=(3.5, 2.23), layout="constrained")
    labels = {
        "portwatch_robust": ("Incumbent / time-only", (4, -8)),
        "R1": ("R1 / R2 fallbacks / R5", (-3, 20)),
        "portwatch_balanced": ("Balanced", (4, 4)),
        "R3": ("R3", (-14, -3)),
        "R4": ("R4", (4, 0)),
        "heuristic": ("Heuristic", (-44, 3)),
    }
    for rule, (label, offset) in labels.items():
        row = data.loc[rule]
        x, y = row.hoursMean, row.costUsdMean / 1000
        front = row.onFrontier
        ax.scatter(x, y, marker="o" if front else "x", s=26,
                   color=PALETTE[0] if front else PALETTE[1])
        ax.annotate(label, (x, y), xytext=offset, textcoords="offset points",
                    fontsize=7.1, ha="right" if rule == "R1" else "left")
    ax.set(xlabel="Mean time regret (h)", ylabel="Mean cost regret (USD k)",
           xlim=(-4, 99), ylim=(-3, 62))
    ax.grid(alpha=.18)
    save(fig, FIGURES, "manuscript-cargo-pareto")


def variance():
    data = read("e2-variance")
    fig, ax = plt.subplots(figsize=(3.5, 2.14), layout="constrained")
    for (name, group), color, marker in zip(data.groupby("method", sort=False), PALETTE, ("o", "^", "s")):
        ax.loglog(group.futuresPerOption, group.standardErrorUsd, label=name, color=color, marker=marker, ms=3.5)
    ax.set(xlabel="Futures per option", ylabel="SE of cost gap (USD)",
           xticks=[256, 1024, 4096, 16384, 65536])
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.legend(frameon=False, fontsize=7, loc="upper right")
    ax.grid(alpha=.22, which="major")
    save(fig, FIGURES, "manuscript-variance")


def tornado():
    data = read("e3-tornado").pivot(index="factor", columns="endpoint", values="keepMinusCapeUsd")
    delta = (data[["low", "high"]].sub(data.base, axis=0) / 1000).copy()
    delta = delta.loc[delta.abs().max(axis=1).sort_values().index]
    fig, ax = plt.subplots(figsize=(3.5, 2.11), layout="constrained")
    ticks = np.arange(len(delta))
    ax.barh(ticks - .16, delta.low, height=.3, color=PALETTE[0], label="Low input")
    ax.barh(ticks + .16, delta.high, height=.3, color=PALETTE[1], label="High input")
    ax.axvline(0, color=".25", linewidth=.8)
    ax.set(yticks=ticks, yticklabels=delta.index, xlabel="Change in cost gap (USD k)")
    ax.tick_params(labelsize=7.7)
    ax.legend(frameon=False, fontsize=7, loc="lower left")
    save(fig, FIGURES, "manuscript-tornado")


def evidence():
    rank = read("e2-stable-rank").set_index("method")["futuresPerOptionToStableRank"]
    variance_rows = read("e2-variance")
    common_n = variance_rows.futuresPerOption.max()
    se = variance_rows[variance_rows.futuresPerOption == common_n].set_index("method")["standardErrorUsd"]
    hindsight = read("e1-exante-vessel")
    suez = read("runtime").query("profile == 'Suez stress extended'")
    e5 = read("e7-case-studies")
    e5_difference = e5[["deltaMeanRegretUsd", "deltaLower95Usd", "deltaUpper95Usd"]]
    if len(e5_difference.drop_duplicates()) != 1:
        raise ValueError("The manuscript's shared E5 difference requires identical fixture estimates")
    records = [
        ("rankRatio", rank["Independent PRNG"] / rank["CRN scrambled Sobol"], "e2-stable-rank.csv; independent / shared Sobol"),
        ("seRatio", se["Independent PRNG"] / se["CRN scrambled Sobol"], "e2-variance.csv; independent / shared Sobol at largest common N"),
        ("seRatioFutures", common_n, "e2-variance.csv; largest common futuresPerOption"),
        ("hindsightCount", len(hindsight), "e1-exante-vessel.csv; row count"),
        ("hindsightPAnyMin", hindsight.pAny.min(), "e1-exante-vessel.csv; min(pAny)"),
        ("hindsightPAnyMax", hindsight.pAny.max(), "e1-exante-vessel.csv; max(pAny)"),
        ("hindsightBestSavingMax", hindsight.bestFixedExpectedSavingHours.max(),
         "e1-exante-vessel.csv; max(bestFixedExpectedSavingHours)"),
        ("suezSecondsMin", suez.seconds.min(), "runtime.csv; Suez stress extended min(seconds)"),
        ("suezSecondsMax", suez.seconds.max(), "runtime.csv; Suez stress extended max(seconds)"),
        ("suezFuturesMin", suez.futures.min(), "runtime.csv; Suez stress extended min(futures)"),
        ("suezFuturesMax", suez.futures.max(), "runtime.csv; Suez stress extended max(futures)"),
        ("e7CaseCount", len(e5), "e7-case-studies.csv; row count"),
        ("e7CaseSwitches", e5.switched.sum(), "e7-case-studies.csv; sum(switched)"),
        ("e7CaseDelta", e5_difference.deltaMeanRegretUsd.iloc[0], "e7-case-studies.csv; common deltaMeanRegretUsd"),
        ("e7CaseDeltaLo", e5_difference.deltaLower95Usd.iloc[0], "e7-case-studies.csv; common deltaLower95Usd"),
        ("e7CaseDeltaHi", e5_difference.deltaUpper95Usd.iloc[0], "e7-case-studies.csv; common deltaUpper95Usd"),
    ]
    with (TABLES / "manuscript-derived.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["metric", "value", "sourceCalculation"])
        writer.writerows(records)


def manifest():
    path = PAPER / "RUN_MANIFEST.json"
    content = json.loads(path.read_text(encoding="utf-8"))
    files = [
        *FIGURES.glob("manuscript-*.pdf"), *TABLES.glob("forecast-v1-*.csv"),
        *TABLES.glob("manuscript-*.csv"), PAPER / "data/forecast-v1-summary.json",
    ]
    for file in files:
        data = file.read_bytes()
        if file.suffix != ".pdf":
            data = data.replace(b"\r\n", b"\n")
        content["artifacts"][file.relative_to(PAPER).as_posix()] = sha256(data).hexdigest()
    content["manuscriptEvidence"] = {
        "forecastV1": "Restricted forecast benchmark retained from v1; see docs/paper/reproduce.py",
        "derived": "python -m scripts.paper_manuscript",
        "tabularHashEncoding": "UTF-8 bytes with LF line endings",
    }
    path.write_text(json.dumps(content, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    architecture()
    horizon_mae()
    pareto()
    variance()
    tornado()
    evidence()
    manifest()
