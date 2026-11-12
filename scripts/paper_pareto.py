"""Compare both regret objectives on common policy support."""

from __future__ import annotations

import numpy as np

from scripts.paper_figures import PALETTE, save
import matplotlib.pyplot as plt
from scripts.paper_score import ci
from src.portwatch_os.decision.paper_corpus import DOMAINS, POLICIES

LABELS = {
    "current_plan": "Current plan", "heuristic": "Heuristic", "portwatch_balanced": "Balanced",
    "portwatch_robust": "Incumbent robust", "time_only": "Time only",
    "R2_keep_current_plan": "R2 → keep", "R2_defer_to_incumbent": "R2 → incumbent",
}


def pareto_rows(rows, seed, resamples, *, domains=DOMAINS, policies=POLICIES, support="native"):
    records = []
    for domain in domains:
        choices = {policy: {} for policy in policies}
        for row in rows:
            if row["domain"] == domain and row["scored"] and row["policy"] in choices:
                choices[row["policy"]][row["case"]] = (row["hoursRegret"], row["costRegret"])
        shared = sorted(set.intersection(*(set(scored) for scored in choices.values())))
        if not shared:
            continue
        design = np.random.default_rng(np.random.SeedSequence([seed, 908, DOMAINS.index(domain)])).integers(
            0, len(shared), (resamples, len(shared))
        )
        samples = {policy: np.asarray([scored[case] for case in shared]) for policy, scored in choices.items()}
        means = {policy: vector.mean(axis=0) for policy, vector in samples.items()}
        for policy, point in means.items():
            frontier = not any(np.all(other <= point + 1e-9) and np.any(other < point - 1e-9)
                               for other in means.values())
            draws = samples[policy][design].mean(axis=1)
            hl, hu = ci(draws[:, 0])
            cl, cu = ci(draws[:, 1])
            records.append({
                "domain": domain, "policy": policy, "support": support, "commonCases": len(shared),
                "availableCases": len(choices[policy]), "hoursMean": point[0], "hoursLower95": hl, "hoursUpper95": hu,
                "costUsdMean": point[1], "costUsdLower95": cl, "costUsdUpper95": cu, "onFrontier": frontier,
            })
    return records


def plot_pareto(rows, directory, *, domains=DOMAINS, support="native"):
    markers = ("o", "s", "^", "D", "v", "P", "X", "h", "<", ">")
    for domain in domains:
        points = [row for row in rows if row["domain"] == domain and row["support"] == support]
        fig, ax = plt.subplots(figsize=(7.4, 4.0))
        if points:
            frontier = sorted({(row["hoursMean"], row["costUsdMean"]) for row in points if row["onFrontier"]})
            if len(frontier) > 1:
                ax.plot(*zip(*frontier), color="#575358", linestyle="--", linewidth=1, label="Pareto frontier")
            groups = {}
            for row in points:
                coordinate = (round(row["hoursMean"], 9), round(row["costUsdMean"], 9))
                groups.setdefault(coordinate, []).append(row)
            for index, coincident in enumerate(groups.values()):
                row = coincident[0]
                # Coincident estimates can have different intervals. Draw each interval.
                color = PALETTE[index % len(PALETTE)]
                for item in coincident:
                    x, y = item["hoursMean"], item["costUsdMean"]
                    ax.hlines(y, item["hoursLower95"], item["hoursUpper95"], color=color, alpha=.36)
                    ax.vlines(x, item["costUsdLower95"], item["costUsdUpper95"], color=color, alpha=.36)
                label = " / ".join(LABELS.get(item["policy"], item["policy"]) for item in coincident)
                ax.scatter(row["hoursMean"], row["costUsdMean"], color=color, marker=markers[index % len(markers)], s=35,
                           label=label, edgecolor="#333333", linewidth=.35, zorder=3)
            basis = "USD 250/h proxy" if domain == "vessel" else "Fictional cargo terms"
            ax.set_title(f"{domain.capitalize()} · {points[0]['commonCases']} common cases · {basis}", loc="left")
            ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), frameon=False, fontsize=8)
        else:
            ax.text(.5, .5, "No cases scored by every policy", ha="center", va="center", transform=ax.transAxes)
        ax.set(xlabel="Mean realised time regret (h)", ylabel="Mean realised cost regret (USD)")
        ax.grid(alpha=.18)
        suffix = "" if support == "native" else f"-{support}"
        save(fig, directory, f"e1-pareto-{domain}{suffix}")
