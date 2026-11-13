"""Generate the supplemental LaTeX and its numeric ledger from committed CSVs."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from check_claims import present


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TABLES = ROOT / "paper/tables"


class Supplement:
    def __init__(self):
        self.rows = []
        self.records = []
        self.tables = {}

    def table(self, filename):
        if filename not in self.tables:
            with (TABLES / f"{filename}.csv").open(encoding="utf-8", newline="") as stream:
                self.tables[filename] = list(csv.DictReader(stream))
        return self.tables[filename]

    def number(self, filename, row, keys, column, spec="number:0"):
        name = f"supp-{len(self.records) + 1}"
        selector = ";".join(f"{key}={row[key]}" for key in keys)
        exact = row[column]
        value = present(exact, spec)
        self.records.append((name, f"paper/tables/{filename}.csv", selector, column, spec, value, exact))
        return rf"\claim{{{name}}}"

    def fields(self, filename, row, keys, columns):
        return [self.number(filename, row, keys, column, spec) for column, spec in columns]

    def grid(self, headers, lines):
        self.rows.extend([
            r"\begin{center}\small",
            r"\begin{tabular}{@{}l" + "r" * (len(headers) - 1) + r"@{}}",
            r"\toprule", " & ".join(headers) + r"\\", r"\midrule",
            *[" & ".join(line) + r"\\" for line in lines],
            r"\bottomrule", r"\end{tabular}", r"\end{center}",
        ])

    def heading(self, title, body=""):
        self.rows.extend([r"\section*{" + title + "}", body])

    def page(self):
        self.rows.append(r"\clearpage")

    def forecast(self):
        self.heading("Forecast calibration by lead",
                     "Coverage, mean width and mean interval score. Width and score are in pressure index points.")
        name = "v3-forecast-intervals"
        rows = self.table(name)
        keys = ("variant", "lead", "nominalPercent")
        for level in ("50", "80", "90"):
            group = [row for row in rows if row["nominalPercent"] == level]
            values = {(r["lead"], r["variant"]): r for r in group}
            level_claim = self.number(name, group[0], keys, "nominalPercent")
            self.rows.append(r"\subsubsection*{Nominal " + level_claim + r"\%}")
            cells = []
            for lead in dict.fromkeys(r["lead"] for r in group):
                label = "Pooled" if lead == "all" else self.number(name, values[lead, "base"], keys, "lead")
                metrics = []
                for method in ("base", "static", "rolling"):
                    row = values[lead, method]
                    metrics.append(" / ".join(self.fields(name, row, keys, (
                        ("coverage", "percent"), ("meanWidth", "number:2"), ("meanIntervalScore", "number:2"),
                    ))))
                cells.append([label, *metrics])
            self.grid(["Lead (days)", "Base: cov. / width / score", "Static: cov. / width / score",
                       "Rolling: cov. / width / score"], cells)

    def regime(self):
        self.heading("Causal regime ablation",
                     r"Paired differences are regime minus history/calendar baseline. Brackets are percentile block-bootstrap intervals. "
                     r"Coverage changes are percentage points. All other differences are in index points. "
                     r"Arm-level data for every lead are in \path{paper/tables/regime-ablation.csv}.")
        name = "regime-ablation"
        rows = self.table(name)
        keys = ("lead", "variant", "nominalPercent", "metric")

        def delta(row, spec):
            est, lo, hi = self.fields(name, row, keys, [(col, spec) for col in ("delta", "lower95", "upper95")])
            return f"{est} [{lo}, {hi}]"

        point = [r for r in rows if r["variant"] == "point"]
        self.grid(["Lead", "Baseline MAE", "Regime MAE", r"$\Delta$ MAE [CI]"], [
            ["Pooled" if r["lead"] == "all" else self.number(name, r, keys, "lead"),
             *self.fields(name, r, keys, [("baseline", "error"), ("regime", "error")]),
             delta(r, "error")]
            for r in point
        ])
        for variant in ("static", "raw"):
            if variant == "raw":
                self.page()
                self.heading("Causal regime ablation, continued")
            for level in ("50", "80", "90"):
                group = [r for r in rows if r["variant"] == variant and r["nominalPercent"] == level]
                lookup = {(r["lead"], r["metric"]): r for r in group}
                level_claim = self.number(name, group[0], keys, "nominalPercent")
                self.rows.append(r"\subsubsection*{" + variant.capitalize() + ", nominal " + level_claim + r"\%}")
                self.grid(["Lead", r"$\Delta$ coverage [CI]", r"$\Delta$ width [CI]", r"$\Delta$ interval score [CI]"], [
                    ["Pooled" if lead == "all" else self.number(name, lookup[lead, "coverage"], keys, "lead"),
                     *[delta(lookup[lead, metric], spec) for metric, spec in (
                         ("coverage", "percent"), ("width", "number:2"), ("intervalScore", "number:2"),
                     )]]
                    for lead in dict.fromkeys(r["lead"] for r in group)
                ])

    def regime_arms(self):
        name = "regime-ablation"
        rows = self.table(name)
        keys = ("lead", "variant", "nominalPercent", "metric")
        for variant in ("static", "raw"):
            self.page()
            self.heading(variant.capitalize() + " regime-ablation arm metrics",
                         "Coverage in percent, then mean width and interval score in index points.")
            for level in ("50", "80", "90"):
                group = [r for r in rows if r["variant"] == variant and r["nominalPercent"] == level]
                lookup = {(r["lead"], r["metric"]): r for r in group}
                self.rows.append(r"\subsubsection*{Nominal " +
                                 self.number(name, group[0], keys, "nominalPercent") + r"\%}")
                values = []
                for lead in dict.fromkeys(r["lead"] for r in group):
                    label = "Pooled" if lead == "all" else self.number(name, lookup[lead, "coverage"], keys, "lead")
                    cells = []
                    for arm in ("baseline", "regime"):
                        cells.append(" / ".join(self.number(name, lookup[lead, metric], keys, arm, spec)
                                     for metric, spec in (("coverage", "percent"), ("width", "number:2"),
                                                          ("intervalScore", "number:2"))))
                    values.append([label, *cells])
                self.grid(["Lead", "History/calendar: cov. / width / score",
                           "Causal regimes: cov. / width / score"], values)

    def skill(self):
        self.heading("Regime threshold and duration diagnostics",
                     "The threshold is fixed per port using the training block. Duration errors use completed spells and count right-censoring separately.")
        name = "regime-skill"
        labels = {"plainHMM": "Geometric HMM", "dwellHMM": "Empirical-dwell HMM"}
        self.grid(["Model", "Lead", "Forecasts", "Events", "Brier", "Log loss"], [
            [labels.get(r["model"], r["model"].capitalize()),
             *self.fields(name, r, ("lead", "model"), [
                 ("lead", "number:0"), ("rows", "number:0"), ("events", "number:0"),
                 ("brier", "number:4"), ("logLoss", "number:4"),
             ])]
            for r in self.table(name)
        ])
        name = "regime-duration"
        self.grid(["Cohort and model", "Spells", "Completed", "Censored", "MAE (days)", "Bias (days)"], [
            [r["stratum"] + " / " + labels[r["model"]],
             *self.fields(name, r, ("stratum", "model"), [
                 ("spells", "number:0"), ("completed", "number:0"), ("censored", "number:0"),
             ]),
             *(self.fields(name, r, ("stratum", "model"), [("maeDays", "error"), ("biasDays", "number:3")])
               if r["maeDays"] else ("--", "--"))]
            for r in self.table(name)
        ])

    def var(self):
        self.heading("Predictive VaR backtests",
                     "An exceedance means realised cost above the predicted quantile of the chosen option. Mean excess is conditional on exceedance. The test is for unconditional coverage.")
        name = "e1-cargo-var"
        labels = {"R2": "R2 conditional", "time_only": "Time only",
                  "R2_keep_current_plan": "R2 fallback: keep", "R2_defer_to_incumbent": "R2 fallback: incumbent"}
        expected = {(r["rule"], r["confidence"]): r for r in self.table("v31-var-expected")}
        keys = ("rule", "confidence")
        lines = []
        for r in self.table(name):
            level, n, events, rate, pval, excess = self.fields(name, r, keys, [
                ("confidence", "percent:0"), ("scored", "number:0"), ("exceedances", "number:0"),
                ("exceedanceRate", "percent"), ("kupiecPValue", "number:3"), ("meanExceedanceUsd", "number:2"),
            ])
            expected_count = self.number("v31-var-expected", expected[r["rule"], r["confidence"]],
                                         keys, "expectedCount", "number:2")
            lines.append([labels.get(r["rule"], r["rule"]), level, n, expected_count, events, rate, pval, excess])
        self.grid(["Rule", "VaR (\\%)", "Cases", "Expected", "Observed", "Rate (\\%)", "Kupiec p", "Mean excess (USD)"], lines)

    def tails(self):
        self.heading("Realised regret and total-cost tails",
                     "Synthetic cases. Brackets are case-bootstrap intervals. Maxima are observed point values. "
                     "Vessel monetary regret uses an illustrative delay proxy. Conditional R2 had zero cost regret for every case it scored.")
        settings = {r["parameter"]: r for r in self.table("manuscript-settings")}
        threshold = self.number("manuscript-settings", settings["tailThreshold"], ("parameter",), "value")
        level = self.number("manuscript-settings", settings["alphaCvar"], ("parameter",), "value", "number:0")
        self.rows.append(r"Exceedance means cost regret above USD " + threshold +
                         r". The realised total-cost CVaR uses nominal " + level + r"\%.")
        for title, name, domain, policies in (
            ("Cargo, all cases", "e1-cost-tails", "cargo", ("portwatch_robust", "time_only", "R1", "R2", "R3", "R4")),
            ("Cargo, excluding the shared maximum", "e1-cost-tails-without-outlier", "cargo", ("portwatch_robust", "time_only", "R1", "R2", "R3", "R4")),
            ("Vessel", "e1-cost-tails", "vessel", ("portwatch_robust", "R1", "R3", "R4")),
        ):
            self.rows.append(r"\subsubsection*{" + title + "}")
            keys = ("domain", "policy", "metric")
            lookup = {(r["policy"], r["metric"]): r for r in self.table(name) if r["domain"] == domain}
            labels = {"portwatch_robust": "Incumbent", "time_only": "Time only", "R2": "R2 conditional"}
            lines = []
            for policy in policies:
                fields = []
                for metric, spec in [
                    ("probabilityCostRegretOver10000", "percent"), ("costRegretP90Usd", "number:0"),
                    ("realisedCostCvar95Usd", "number:0"),
                ]:
                    r = lookup[policy, metric]
                    point, lo, hi = self.fields(name, r, keys, [(c, spec) for c in ("estimate", "lower95", "upper95")])
                    fields.append(f"{point} [{lo}, {hi}]")
                r = lookup[policy, "costRegretWorstUsd"]
                n, worst = self.fields(name, r, keys, [("pairedCases", "number:0"), ("estimate", "number:0")])
                case = "--" if policy == "R2" else self.number(name, r, keys, "worstCaseIds", "literal")
                lines.append([labels.get(policy, policy), n, *fields, worst + " (" + case + ")"])
            self.grid(["Rule", "Cases", "Exceedance (\\%)", "p" + self.number("manuscript-settings", settings["nominal90"], ("parameter",), "value") + " regret (USD)",
                       "Realised CVaR (USD)", "Worst (USD, case)"], lines)

    def stress(self):
        self.heading("Pressure-width and wait-slope stress grid",
                     "Synthetic cargo. The paired difference is mean regret minus the calibrated baseline. The baseline uses the original width and wait slope.")
        name = "v3-stress-grid"
        data = self.table(name)
        keys = ("rule", "k", "m")
        rows = {(r["rule"], r["k"], r["m"]): r for r in data}
        lines = []
        for r in data:
            if r["rule"] != "R1":
                continue
            k, m, n = self.fields(name, r, keys, [("k", "number:1"), ("m", "number:0"), ("pairs", "number:0")])
            paired = []
            for rule in ("R1", "R3"):
                group = rows[rule, r["k"], r["m"]]
                switches, est, lo, hi = self.fields(name, group, keys, [
                    ("switches", "number:0"), ("deltaRegretUsd", "number:0"),
                    ("deltaLower95Usd", "number:0"), ("deltaUpper95Usd", "number:0"),
                ])
                paired.extend([switches, f"{est} [{lo}, {hi}]"])
            lines.append([k, m, n, *paired])
        self.grid(["Width", "Slope", "Pairs", "R1 switches", r"R1 $\Delta$ (USD)", "R3 switches", r"R3 $\Delta$ (USD)"], lines)
        self.heading("Wait-cost mechanism", "Median absolute changes across options versus the calibrated baseline. "
                     "Cost components are isolated by paired repricing with berth exposure removed. "
                     "Tail wait is the upper-tail mean of the attributed cost. Total CVaR is the marginal contribution to the total-cost objective.")
        name = "v31-wait-mechanism"
        self.grid(["Width", "Slope", "Options", "Mean wait cost", "Tail wait cost", "Total CVaR", "Raw wait (h)", "Floor (h)"], [
            self.fields(name, r, ("k", "m"), [
                ("k", "number:1"), ("m", "number:0"), ("options", "number:0"),
                ("meanWaitDeltaMedianAbsUsd", "number:0"), ("tailWaitDeltaMedianAbsUsd", "number:0"),
                ("totalCvarWaitDeltaMedianAbsUsd", "number:0"), ("rawWaitDeltaMeanHours", "number:2"),
                ("floorCorrectionDeltaMeanHours", "number:2"),
            ])
            for r in self.table(name)
        ])

    def robustness(self):
        self.heading("Hidden-outcome robustness",
                     "Synthetic mean cargo cost-regret gain of R1 against the robust incumbent. "
                     "Brackets give paired case-bootstrap intervals. The archived source uses the choice-identical R5 label.")
        name = "e6-r5-gain"
        lines = []
        for r in self.table(name):
            n, point, lo, hi, rate, rlo, rhi = self.fields(name, r, ("scenario",), [
                ("pairedCases", "number:0"), ("gainUsd", "number:0"), ("gainLower95Usd", "number:0"),
                ("gainUpper95Usd", "number:0"), ("retainedFraction", "percent:1"),
                ("retainedLower95", "percent:1"), ("retainedUpper95", "percent:1"),
            ])
            lines.append([r["scenario"], n, f"{point} [{lo}, {hi}]", f"{rate} [{rlo}, {rhi}]"])
        self.grid(["Scenario", "Cases", "Gain (USD)", "Retained (\\%)"], lines)
        self.heading("Suez case sensitivity",
                     "The synthetic keep-minus-Cape cost gap changes when one declared input is varied at a time. "
                     "The bars show the gap relative to the baseline scenario.")
        self.rows.extend([r"\begin{center}", r"\includegraphics[width=\suppfigurewidth]{manuscript-tornado.pdf}", r"\end{center}"])

    def additional_figures(self):
        self.heading("Forecast and decision figures")
        for figure, description in (
            ("manuscript-forecast-mae.pdf", "Forecast MAE by lead for the main variants and persistence."),
            ("manuscript-cargo-pareto.pdf", "Synthetic cargo time--cost frontier. Coincident rules share a marker."),
            ("manuscript-variance.pdf", "Cost-gap standard error versus futures per option for the synthetic Suez case."),
        ):
            self.rows.extend([r"\begin{center}", description + r"\par\smallskip",
                              r"\includegraphics[width=\suppfigurewidth]{" + figure + "}", r"\end{center}"])


    def port_forecast_value(self):
        settings = "port-value-settings"
        read = {row["parameter"]: row for row in self.table(settings)}

        def setting(key, spec="number:0"):
            return self.number(settings, read[key], ("parameter",), "value", spec)

        self.heading("Port-approach value of forecast",
                     "The preregistered test scored " + setting("cases") + " synthetic cases at " +
                     setting("ports") + " ports in " + setting("arrivalDates") + " planned arrival dates. "
                     "The closure-free options were keep, slow down, speed up and divert to an assumed compatible port. "
                     "The mapped wait was proportional to the option's realised port-date pressure, with its slope set by "
                     "the training mean pressure and the official scale anchors: " + setting("allMajorHours", "number:2") +
                     " h (all major ports) or " + setting("containerHours", "number:2") + " h (container vessels). "
                     "The wait oracle knew each option's mapped wait; other inputs were still uncertain. "
                     "Regret uses the hindsight minimum separately for cost and time. Intervals use " + setting("resamples") +
                     " paired circular bootstrap resamples in blocks of " + setting("blockLength") + " arrival dates.")
        metrics = ("costMean", "costP90", "hoursMean", "hoursP90")
        tail = "p" + self.number("manuscript-settings",
                                 next(r for r in self.table("manuscript-settings") if r["parameter"] == "nominal90"),
                                 ("parameter",), "value", "number:0")
        headers = ["Rule and arm", "Mean USD", tail + " USD", "Mean h", tail + " h"]

        def intervals(filename, axis, labels):
            rows = {(r["rule"], r[axis], r["metric"]): r for r in self.table(filename)}
            lines = []
            for rule in ("R1", "R3"):
                for code, name in labels:
                    cells = []
                    for metric in metrics:
                        spec = "usd" if metric.startswith("cost") else "number:2"
                        e, lo, hi = self.fields(filename, rows[rule, code, metric], ("rule", axis, "metric"),
                                               [(k, spec) for k in ("estimate", "lower95", "upper95")])
                        cells.append(f"{e} [{lo}, {hi}]")
                    lines.append([f"{rule} {name}", *cells])
            return lines

        self.grid(headers, intervals("port-value-levels", "arm", (
            ("fallback", "fallback"), ("base", "base"), ("static", "static"), ("oracle", "wait oracle"),
        )))
        self.heading("Port-approach choices", "Counts on the same cases. No fallback choice was based on a port forecast.")
        name = "port-value-choices"
        self.grid(["Rule and arm", "Keep", "Slow", "Speed", "Divert", "Switched vs fallback", "Switched vs base"], [
            [f"{r['rule']} {r['arm']}", *self.fields(name, r, ("rule", "arm"), [(k, "number:0") for k in
             ("keep", "slow", "speed", "divert", "switchVsFallback", "switchVsBase")])]
            for r in self.table(name)
        ])
        self.heading("Port-approach paired contrasts",
                     "Positive values in the fallback contrasts favour the forecast. "
                     "Positive oracle gaps mean the forecast had higher regret. "
                     "Changing the fallback also changes the wait scale. Base minus static isolates the interval change. "
                     "Quantile contrasts subtract the two arm-specific empirical quantiles. Brackets give paired percentile intervals.")
        self.grid(["Rule and contrast", *headers[1:]], intervals("port-value-contrasts", "contrast", (
            ("value-base", "fallback minus base"), ("value-static", "fallback minus static"),
            ("gap-base", "base minus oracle"), ("gap-static", "static minus oracle"),
            ("base-minus-static", "base minus static"),
        )))

    def generate(self):
        for position, section in enumerate((self.forecast, self.regime, self.skill, self.var, self.tails, self.stress, self.robustness, self.additional_figures, self.port_forecast_value)):
            if position:
                self.page()
            section()
            if section == self.regime:
                self.regime_arms()
        document = r"""\documentclass[conference,onecolumn]{IEEEtran}
\usepackage[T1]{fontenc}
\usepackage{booktabs,graphicx,url}
\graphicspath{{figures/}{../../paper/figures/}}
\newcommand{\claim}[1]{\csname paperclaim@#1\endcsname}
\newcommand{\suppfigurewidth}{.57\columnwidth}
\input{supplement-values.tex}
\title{Supplement: Do Better Port-Pressure Intervals Change Cargo-Aware Voyage Decisions? A Monte Carlo Study for Indian Ports}
\AtBeginDocument{\special{pdf:docinfo << /Title (Supplement: Do Better Port-Pressure Intervals Change Cargo-Aware Voyage Decisions? A Monte Carlo Study for Indian Ports) >>}}
\author{Ananya Prabhu, Preksha S Hiremath, Raghhav Malani, Raza Naqvi, and Nazmin Begum}
\begin{document}
\maketitle
""" + "\n".join(self.rows) + "\n\\end{document}\n"
        ledger = "# Supplemental numeric claims ledger\n\nExact committed values follow the rounded display. The manuscript ledger describes the same rounding policy.\n\n| Claim | Source | Row | Column | Format | Value | Exact source value |\n|---|---|---|---|---|---|---|\n"
        ledger += "".join("| " + " | ".join(row) + " |\n" for row in self.records)
        return {"supplement.tex": document, "SUPPLEMENT_CLAIMS.md": ledger}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the generated files without rewriting")
    args = parser.parse_args()
    for filename, value in Supplement().generate().items():
        path = HERE / filename
        if args.check:
            if path.read_text(encoding="utf-8") != value:
                raise ValueError(f"Stale generated file: {path}")
        else:
            path.write_text(value, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
