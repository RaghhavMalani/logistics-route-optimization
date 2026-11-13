"""Rebuild the preregistered cargo-risk paper from the repository inputs."""

from __future__ import annotations

import argparse
import csv
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import paper_e6 as robustness, paper_exante as exante, paper_figures as figs, paper_score as scoring
from scripts.paper_pareto import LABELS, pareto_rows, plot_pareto
from src.portwatch_os.decision.commercial import digest
from src.portwatch_os.decision.paper_corpus import PAPER_SEED, POLICIES

FOLLOWUP_REGISTRATION = "5a4c1d8cfd86a5f79cd9e64af4ac3ef993e9aeb7"
E7_REGISTRATION = "10bc7d47ea0d25bebedb69ca45c0d7d50f4d598c"
E7_GATE_HEADING = b"\n## E7 protocol"
V3_GATE_HEADING = b"\n## Paper v3 follow-up protocol"


def canonical_bytes(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def locked_registration(seed, *, smoke):
    path = ROOT / "paper/PREREGISTRATION.json"
    registration = json.loads(path.read_text(encoding="utf-8-sig"))
    canonical = {key: value for key, value in registration.items() if key != "registrationHash"}
    if digest(canonical) != registration["registrationHash"]:
        raise RuntimeError("Invalid preregistration digest")
    if not smoke:
        committed = subprocess.check_output(["git", "show", "HEAD:paper/PREREGISTRATION.json"], cwd=ROOT)
        if committed.replace(b"\r\n", b"\n") != canonical_bytes(path) or seed != registration["seed"]:
            raise RuntimeError("A confirmatory run requires the committed preregistration and its exact seed")
        for relative, expected in registration["registeredInputs"].items():
            if sha256(canonical_bytes(ROOT / relative)).hexdigest() != expected:
                raise RuntimeError(f"Frozen input changed: {relative}")
        if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no",
                                    "--", "scripts", "src", "requirements-paper.txt"], cwd=ROOT).strip():
            raise RuntimeError("Commit experiment code before the confirmatory run")
        subprocess.check_call(["git", "merge-base", "--is-ancestor", FOLLOWUP_REGISTRATION, "HEAD"], cwd=ROOT)
        gate = "docs/DECISION_POLICY_GATE.md"
        followup = subprocess.check_output(["git", "show", f"{FOLLOWUP_REGISTRATION}:{gate}"], cwd=ROOT)
        legacy_gate = canonical_bytes(ROOT / gate).split(E7_GATE_HEADING, 1)[0]
        if followup.replace(b"\r\n", b"\n").rstrip(b"\n") != legacy_gate.rstrip(b"\n"):
            raise RuntimeError("The preregistered follow-up gate changed")
    return registration


def tex_escape(value):
    substitutions = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
                     "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "\\": r"\textbackslash{}"}
    return "".join(substitutions.get(char, char) for char in str(value))


def table(directory, name, rows, columns=None, *, latex=True):
    headers = list(dict.fromkeys(key for row in rows for key in row)) if columns is None else list(columns)
    path = directory / f"{name}.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=headers, lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    if latex:
        body = [r"% Requires \usepackage{booktabs}", r"\begin{tabular}{" + "l" * len(headers) + "}", r"\toprule"]
        body += [" & ".join(map(tex_escape, headers)) + r" \\", r"\midrule"]
        for row in rows:
            values = []
            for key in headers:
                value = row.get(key)
                values.append(tex_escape("--" if value is None else f"{value:.6g}" if isinstance(value, float) else value))
            body.append(" & ".join(values) + r" \\")
        body += [r"\bottomrule", r"\end{tabular}"]
        (directory / f"{name}.tex").write_text("\n".join(body) + "\n", encoding="utf-8", newline="\n")
    return path


def linked(name, line, label="CSV row"):
    return f"[{label}](../../paper/tables/{name}.csv#L{line})"


def interval_text(row, estimate, lower, upper, digits=2):
    values = (row[estimate], row[lower], row[upper])
    if any(value is None for value in values):
        return "—"
    point, lo, hi = values
    return f"{point:,.{digits}f} [{lo:,.{digits}f}, {hi:,.{digits}f}]"


def tail_results(rows, title="Realised cost tails", source="e1-cost-tails"):
    lines = ["", f"### {title}", "",
             "Brackets give 95% case-bootstrap intervals for p90, CVaR95 and the exceedance share. The maximum is "
             "an observed point with its case ID. Cost CVaR95 uses total realised cost across cases. The other "
             "columns use regret relative to the realised cost oracle. Plain R2 uses its scored choices.",
             "", "| Corpus | Rule | Pairs | p90 cost regret (USD) | Worst cost regret (USD) | Cost CVaR95 (USD) | P(regret > $10k) |",
             "|---|---|---:|---:|---:|---:|---:|"]
    groups = {}
    for row in rows:
        groups.setdefault((row["domain"], row["policy"], row["pairedCases"]), {})[row["metric"]] = row
    for (domain, policy, pairs), group in groups.items():
        p90, cvar = (interval_text(group[metric], "estimate", "lower95", "upper95", digits=0) for metric in
                     ("costRegretP90Usd", "realisedCostCvar95Usd"))
        maximum = group["costRegretWorstUsd"]
        cases = maximum["worstCaseIds"].split(", ")
        display = ", ".join(cases[:3]) + (f" and {len(cases) - 3} ties" if len(cases) > 3 else "")
        worst = f"{maximum['estimate']:,.0f} ({display})"
        probability = group["probabilityCostRegretOver10000"]
        p = "{:.1%} [{:.1%}, {:.1%}]".format(*(probability[key] for key in ("estimate", "lower95", "upper95")))
        lines.append(f"| {domain} | {LABELS.get(policy, policy)} | {pairs} | " + " | ".join([p90, worst, cvar, p]) + " |")
    lines += ["", f"[Exact estimates, maximum case IDs and paired differences](../../paper/tables/{source}.csv)"]
    return lines


def followup_results(hindsight, gains):
    lines = ["", "## Ex-ante audit of the ten vessel hindsight cases", "",
             "Probabilities use the same frozen Monte Carlo futures that were available at the decision. "
             "The first column of probabilities lets the intervention vary by future. The next uses a fixed option.", "",
             "| Case | Hindsight time gain (h) | P(any beats keep) | Largest P(fixed option beats keep) | P(modelled hindsight winner beats keep) | Best fixed expected time saving (h) |",
             "|---|---:|---:|---:|---:|---:|"]
    for i, row in enumerate(hindsight, 2):
        values = ["—" if row[key] is None else f"{row[key]:.1%}" for key in ("pAny", "pFixed", "pHindsightWinner")]
        saving = row["bestFixedExpectedSavingHours"]
        saving = f"{saving:.2f}" if saving is not None else "—"
        lines.append(f"| {row['case']} {linked('e1-exante-vessel', i, 'row')} | {row['realisedTimeGainHours']:.2f} | "
                     + " | ".join(values) + f" | {saving} |")
    n = len(hindsight)
    majority = sum((row["pFixed"] or 0) >= .50 for row in hindsight)
    threshold = sum((row["pFixed"] or 0) >= .90 for row in hindsight)
    benefit = sum((row["bestFixedExpectedSavingHours"] or 0) > 0 for row in hindsight)
    lines += ["", f"A fixed option had at least even odds in **{majority}/{n}** cases and reached the frozen 90% threshold "
              f"in **{threshold}/{n}**. A fixed option had positive modelled expected time savings in **{benefit}/{n}**. "
              + ("The frozen model supplied no majority-supported intervention for this subgroup. " if majority == 0 else "")
              + "A zero estimate means no simulated wins in this run. [Per-case probabilities and numerical intervals](../../paper/tables/e1-exante-vessel.csv)",
              "", "[Model expected versus realised regret by rule and objective](../../paper/tables/e1-expected-realised.csv) "
              "reports both realised oracle definitions, paired counts and 95% intervals for realised minus model regret.",
              "", "## E6 · Robustness to hidden-truth misspecification", "",
              "Positive USD gain favours R5 over the incumbent. The retained percentage divides each gain by the nominal "
              "gain on the same scored cases. Intervals use matched case resampling.", "",
              "| Scenario | Cases | R5 cargo gain (USD) [95% CI] | Nominal gain (USD) | Gain retained [95% CI] |",
              "|---|---:|---:|---:|---:|"]
    for i, row in enumerate(gains, 2):
        fraction = tuple(row[key] for key in ("retainedFraction", "retainedLower95", "retainedUpper95"))
        retained = "—" if any(value is None for value in fraction) else "{:.1%} [{:.1%}, {:.1%}]".format(*fraction)
        amount = interval_text(row, "gainUsd", "gainLower95Usd", "gainUpper95Usd")
        lines.append(f"| {row['scenario']} {linked('e6-r5-gain', i, 'row')} | {row['pairedCases']} | {amount} | "
                     f"{row['nominalGainUsd']:,.2f} | {retained} |")
    lines += ["", "The [E6 rule table](../../paper/tables/e6-policy.csv) reports mean and p90 regret for both objectives "
              "and corpora, plus paired intervals, captures and coverage. Fuel and congestion are outside the vessel "
              "scorecard. [Case scores](../../paper/data/e6-case-scores.csv)"]
    return lines


def update_threats(path, gains):
    header = "## Observed sensitivity under E6"
    previous = path.read_text(encoding="utf-8").split(header, 1)[0].rstrip()
    combined = next(row for row in gains if row["scenario"] == "Compound adverse")
    gain = interval_text(combined, "gainUsd", "gainLower95Usd", "gainUpper95Usd")
    paragraph = (f"The compound stress yielded a paired cargo gain of USD {gain} (estimate and 95% interval). "
                 "The stress cases share the nominal options, delay and cost equations and closure fizzle assumptions. "
                 "This measures sensitivity to specified changes in the hidden distribution. Prospective fleet performance "
                 "requires separately observed cases. The vessel scorecard does not price fuel or include port congestion. "
                 "[Compound result](../../paper/tables/e6-r5-gain.csv#L8)")
    path.write_text(f"{previous}\n\n{header}\n\n{paragraph}\n", encoding="utf-8", newline="\n")


def results(output, rows, deltas, stable, checks, contrast, case_rows, break_even, bench,
            *, hindsight, gains, contrasts, frontier, r2_support, cost_tails, choice_agreement):
    lines = [
        "# Cargo risk study results", "",
        "The vessel corpus uses a synthetic USD 250/h proxy. The cargo corpus prices fictional terms. "
        "Intervals on policy differences use paired case bootstrap resampling and describe this case-generating design. "
        "See [methods](METHODS.md) and [threats to validity](THREATS.md).", "",
        "## E1 · Held-out policy comparison", "",
        "| Corpus | Policy | Scored | Time regret mean / p90 (h) | Cost regret mean / p90 (USD) | Δ mean time [95% CI] | Δ mean cost [95% CI] | Act-best captures |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for i, row in enumerate(rows, 2):
        domain, policy = row["domain"], row["policy"]
        cells = []
        for objective in ("hoursMean", "costUsdMean"):
            j, delta = next((j, d) for j, d in enumerate(deltas, 2)
                            if (d["domain"], d["policy"], d["metric"]) == (domain, policy, objective))
            cells.append(interval_text(delta, "differenceVsIncumbent", "lower95", "upper95") + " " + linked('e1-paired', j, 'Δ'))
        lines.append(f"| {domain} | {policy} | {row['scored']}/{row['offered']} | {row['hoursMean']:.2f} / "
                     f"{row['hoursP90']:.2f} | {row['costUsdMean']:.2f} / {row['costUsdP90']:.2f} | {' | '.join(cells)} | "
                     f"{row['captured']}/{row['actIsBest']} {linked('e1-policy', i, 'E1')} |")
    lines += ["", "The [E1 summary](../../paper/tables/e1-policy.csv), [paired intervals](../../paper/tables/e1-paired.csv) "
              "and [signed-rank results](../../paper/tables/e1-signed-rank.csv) include the remaining metrics.",
              "", "### Cargo rule ablation", "",
              "The [ablation table](../../paper/tables/e1-ablation.csv) reports R1–R5, the robust incumbent and the time-only rule. "
              "Its [paired intervals](../../paper/tables/e1-ablation-paired.csv) use each rule's common scored cases with the incumbent. "
              "R2 can abstain, so inspect coverage before comparing means.", ""]
    for i, row in enumerate(contrasts, 2):
        if row["metric"] in ("hoursMean", "costUsdMean"):
            unit = "h" if row["metric"] == "hoursMean" else "USD"
            value = interval_text(row, "differenceVsReference", "lower95", "upper95")
            lines.append(f"- {row['policy']} minus R1 · mean regret ({unit}) {value} on {row['pairedCases']} cases. "
                         f"{linked('e1-mechanism-paired', i)}")
    by_domain = {row["domain"]: row for row in choice_agreement}
    counts = [f"{by_domain[domain]['matchingChoices']}/{by_domain[domain]['pairedCases']} {domain} cases"
              for domain in ("cargo", "vessel")]
    lines += ["", f"R1 and R5 chose identical options in **{counts[0]}** and **{counts[1]}**."]
    if all(row["matchingChoices"] == row["r1Scored"] == row["r5Scored"] > 0 for row in choice_agreement):
        lines[-1] += (" The time-only versus R1 contrast attributes the observed cargo cost gain to the cost objective. "
                      "The hybrid gate added zero measured gain on either corpus.")
    lines += ["", "### R2 on common cargo support", "",
              "The conditional row uses cases where R2 chose an option. The fallback rows fill its abstentions with the "
              "recorded keep or incumbent choice. Deltas compare each row with the incumbent on the same cases.", "",
              "| R2 scoring | Pairs | Fallbacks | Mean time regret (h) | Mean cost regret (USD) | Δ time (h) [95% CI] | Δ cost (USD) [95% CI] |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for row in r2_support:
        time = interval_text(row, "timeDifferenceHours", "timeLower95Hours", "timeUpper95Hours")
        cost = interval_text(row, "costDifferenceUsd", "costLower95Usd", "costUpper95Usd")
        label = LABELS.get(row["policy"], "R2 conditional")
        lines.append(f"| {label} | {row['pairedCases']} | {row['fallbackCases']} | {row['meanTimeRegretHours']:,.2f} | "
                     f"{row['meanCostRegretUsd']:,.2f} | {time} | {cost} |")
    lines += ["", "[R2 support table](../../paper/tables/e1-r2-support.csv)",
              "", "### Common-support Pareto comparison", ""]
    for domain, support, label in (("vessel", "native", "Vessel"), ("cargo", "native", "Cargo, conditional R2"),
                                   ("cargo", "fallbacks", "Cargo, R2 with either fallback")):
        i, row = next((i, row) for i, row in enumerate(frontier, 2) if (row["domain"], row["support"]) == (domain, support))
        stem = f"e1-pareto-{domain}" if support == "native" else f"e1-pareto-{domain}-{support}"
        lines.append(f"- {label} · {row['commonCases']} cases scored by every plotted rule. "
                     f"[Pareto plot](../../paper/figures/{stem}.pdf) · {linked('e1-pareto', i, 'shared denominator')}")
    lines += tail_results(cost_tails)
    lines += ["", "### Preregistered R5 decision", "",
              f"**{'Promote' if all(row['passes'] for row in checks) else 'Do not promote'}** under the committed gate.", ""]
    for i, row in enumerate(checks, 2):
        estimate = row["observed"]
        observed = f"{estimate:.4g}" if estimate is not None else "unavailable"
        lines.append(f"- {row['split']} · {row['metric']} · {observed} {row['comparison']} {row['threshold']:.4g} "
                     f"· {'pass' if row['passes'] else 'fail'}. {linked('r5-promotion', i)}")
    lines += ["", "## E2 · Variance reduction", "",
              "[Log–log plot](../../paper/figures/e2-variance.pdf) · [SE and intervals](../../paper/tables/e2-variance.csv)", ""]
    for i, row in enumerate(stable, 2):
        first = row["futuresPerOptionToStableRank"]
        lines.append(f"- {row['method']} · {first if first else 'no stable tier'} futures per option. {linked('e2-stable-rank', i)}")
    lines += ["", "## E3 · Sensitivity", "",
              "[Tornado](../../paper/figures/e3-tornado.pdf) · [endpoints](../../paper/tables/e3-tornado.csv) · "
              "[Sobol indices and intervals](../../paper/tables/e3-sobol.csv) · [index plot](../../paper/figures/e3-sobol.pdf)",
              "", "## E4 · Cargo-blind comparison", ""]
    for i, row in enumerate(contrast, 2):
        lines.append(f"- {row['metric']} · {row['estimate']:.4g}, 95% CI [{row['lower95']:.4g}, {row['upper95']:.4g}], "
                     f"{row['pairedCases']} paired cases. {linked('e4-cargo-blind', i)}")
    lines += ["", "## E5 · Case studies", ""]
    for i, row in enumerate(case_rows, 2):
        if row["selectedR1"]:
            key = row["case"]
            lines.append(f"- {key} · {row['reasonR1']} {linked('e5-cases', i)} "
                         f"[Arrival fan](../../paper/figures/e5-{key}-arrival.pdf) · "
                         f"[Cost distribution](../../paper/figures/e5-{key}-cost.pdf)")
    lines += ["", "The recorded Ever Given reopening is scored separately in the "
              "[conditional replay table](../../paper/tables/e5-historical-conditional.csv).", ""]
    for i, row in enumerate(break_even, 2):
        bracket = (f"{row['lowerHours']:.2f}–{row['upperHours']:.2f} h" if "lowerHours" in row else
                   f"no flip from {row['gridMinHours']:.0f} to {row['gridMaxHours']:.0f} h")
        lines.append(f"- {row['case']} · {bracket}. {linked('e3-break-even', i)}")
    lines += ["", "[All rule choices](../../paper/tables/e5-rule-choices.csv) · "
              "[Excluded cost components](../../paper/tables/e5-unknown-costs.csv)", "", "## Runtime", ""]
    for i, row in enumerate(bench, 2):
        lines.append(f"- {row['profile']} · {row['seconds']:.3f} s · {row['options']} options × {row['consignments']} consignments · "
                     f"{row['futures']} futures · {row['stop']} at USD {row['pairedSeUsd']:.2f} SE. {linked('runtime', i)}")
    lines += ["", "The extended stress calculation uses complete nested Sobol prefixes and leaves the interactive budget fixed. "
              "A row marked maximum N did not meet the USD 25 error target at the preregistered cap. "
              "[All convergence tiers](../../paper/tables/e5-suez-convergence.csv)"]
    lines += followup_results(hindsight, gains)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def run_e7(output, seed, forecast_python):
    from scripts import paper_e7

    started = perf_counter()
    gate = "docs/DECISION_POLICY_GATE.md"
    subprocess.check_call(["git", "merge-base", "--is-ancestor", E7_REGISTRATION, "HEAD"], cwd=ROOT)
    registered_gate = subprocess.check_output(["git", "show", f"{E7_REGISTRATION}:{gate}"], cwd=ROOT)
    e7_gate = canonical_bytes(ROOT / gate).split(V3_GATE_HEADING, 1)[0].rstrip(b"\n") + b"\n"
    if registered_gate.replace(b"\r\n", b"\n") != e7_gate:
        raise RuntimeError("The registered E7 protocol changed")
    registration = locked_registration(seed, smoke=False)
    manifest_path = output / "RUN_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest["seed"] != seed or manifest["selected"] != registration["selected"]:
        raise RuntimeError("E7 requires the published E1–E6 evidence on the same seed and rules")
    for artifact in ("data/test-case-scores.csv", "tables/e5-cases.csv", "tables/e1-r2-support.csv"):
        if sha256(canonical_bytes(output / artifact)).hexdigest() != manifest["artifacts"][artifact]:
            raise RuntimeError(f"Published comparison input changed: {artifact}")

    forecast_start = perf_counter()
    subprocess.check_call([
        forecast_python, "-m", "scripts.paper_e7_forecast", "--output", str(output.resolve())
    ], cwd=ROOT)
    forecast_seconds = perf_counter() - forecast_start
    paper_e7.run(output, seed, registration["selected"])
    manifest["e7"] = {
        "registrationCommit": E7_REGISTRATION,
        "codeCommit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "protocolSha256": sha256(e7_gate).hexdigest(),
        "seed": seed, "bootstrapResamples": paper_e7.BOOTSTRAPS,
        "scope": "retrospective coverage and synthetic forecast overlays on frozen decisions",
        "forecast": json.loads((output / "data/e7-forecast-metadata.json").read_text(encoding="utf-8")),
        "decisionDependencies": {name: version(name) for name in ("numpy", "pandas", "scipy", "pydantic", "matplotlib")},
        "seedDerivation": "[master,711,horizon] assignment; [master,712,case] reference; "
                          "[master,713,rule] E1 bootstrap; [master,714,case] E5 bootstrap",
        "runtimeSeconds": {"forecast": forecast_seconds, "total": perf_counter() - started},
    }
    manifest["artifacts"].update({
        file.relative_to(output).as_posix(): sha256(
            canonical_bytes(file) if file.suffix in (".csv", ".json") else file.read_bytes()
        ).hexdigest()
        for folder in ("data", "tables", "figures") for file in (output / folder).glob("e7-*")
        if file.is_file()
    })
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"E7 finished in {manifest['e7']['runtimeSeconds']['total']:.2f}s", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--all", action="store_true")
    modes.add_argument("--smoke", action="store_true")
    modes.add_argument("--port-forecast", action="store_true", help="Run the registered port-approach test")
    modes.add_argument("--e7", action="store_true")
    parser.add_argument("--seed", type=int, default=PAPER_SEED)
    parser.add_argument("--output", type=Path)
    modes.add_argument("--regime", action="store_true", help="Run only the preregistered causal regime ablation")
    parser.add_argument("--forecast-python", default=sys.executable,
                        help="Interpreter for the E7 forecast environment")
    args = parser.parse_args()
    seed, smoke = args.seed, args.smoke
    if args.port_forecast:
        from scripts import paper_value_forecast

        paper_value_forecast.run((args.output or ROOT / "paper").resolve(), seed)
        return
    if args.regime:
        subprocess.check_call([args.forecast_python, "-m", "scripts.paper_regime",
                               "--output", str(args.output.resolve() if args.output else ROOT / "paper"), "--seed", str(seed)], cwd=ROOT)
        return
    if args.e7:
        run_e7(args.output or ROOT / "paper", seed, args.forecast_python)
        return
    started = perf_counter()
    registration = locked_registration(seed, smoke=smoke)
    output = args.output or ROOT / ("work/paper-smoke" if smoke else "paper")
    output.mkdir(parents=True, exist_ok=True)
    tables, figures, data = (output / name for name in ("tables", "figures", "data"))
    for folder in (tables, figures, data):
        folder.mkdir(exist_ok=True)
    runtimes = {}
    settings = registration["selected"]
    resamples = 99 if smoke else 10_000
    splits = ("tuning",) if smoke else ("validation", "test")
    scores, offered = {}, {}
    exante_cases, hindsight = [], []

    def collect_diagnostics(case, problem, nominal):
        regret, missed = exante.diagnostic_case(case, problem, nominal, seed, smoke)
        exante_cases.extend(regret)
        if missed is not None:
            hindsight.append(missed)

    for split in splits:
        now = perf_counter()
        if split == splits[-1]:
            scores[split], e6_cases, failures = robustness.study_split(
                split, seed, settings, smoke, diagnostics=collect_diagnostics,
            )
            table(data, "e6-case-scores", e6_cases, latex=False)
        else:
            scores[split], failures = scoring.score_split(split, seed, settings, smoke)
        offered[split] = 2 if smoke else registration["corpora"][split][1]
        table(data, f"{split}-case-scores", scores[split], latex=False)
        table(data, f"{split}-excluded", failures, ("id", "domain", "split", "error"), latex=False)
        runtimes[f"score_{split}"] = perf_counter() - now
    now = perf_counter()
    scored = scores[splits[-1]]
    choice_agreement = scoring.r1_r5_agreement(scored)
    summary, intervals, signed_ranks = scoring.compare(scored, seed, resamples, offered[splits[-1]])
    contrast = scoring.time_only_comparison(scored, seed, resamples)
    checks = [] if smoke else scoring.promotion(scores, registration["gate"], offered)
    for name, rows in (("e1-policy", summary), ("e1-paired", intervals), ("e1-signed-rank", signed_ranks),
                       ("e4-cargo-blind", contrast), ("r5-promotion", checks)):
        table(tables, name, rows)
    with_fallbacks = scored + scoring.cargo_r2_fallbacks(scored)
    ablation = scoring.ablation(with_fallbacks, seed, resamples, offered[splits[-1]])
    for name, rows in zip(("e1-ablation", "e1-ablation-paired", "e1-ablation-signed-rank", "e1-mechanism-paired"),
                          ablation, strict=True):
        table(tables, name, rows)
    r2_support = scoring.r2_support_summary(*ablation[:2])
    table(tables, "e1-r2-support", r2_support)
    cost_tails = scoring.cost_tail_comparisons(with_fallbacks, seed, resamples)
    table(tables, "e1-cost-tails", cost_tails)
    fallback_policies = tuple(policy for policy in POLICIES if policy != "R2") + scoring.R2_VARIANTS[1:]
    frontier = pareto_rows(scored, seed, resamples) + pareto_rows(
        with_fallbacks, seed, resamples, domains=("cargo",), policies=fallback_policies, support="fallbacks",
    )
    table(tables, "e1-pareto", frontier)
    plot_pareto(frontier, figures)
    plot_pareto(frontier, figures, domains=("cargo",), support="fallbacks")
    runtimes["e1_e4_summary"] = perf_counter() - now
    now = perf_counter()
    e6_comparisons = robustness.regret_comparisons(e6_cases, seed, resamples, offered[splits[-1]])
    e6_gain = robustness.cargo_gain(e6_cases, seed, resamples)
    table(tables, "e6-policy", e6_comparisons)
    table(tables, "e6-r5-gain", e6_gain)
    runtimes["e6_summary"] = perf_counter() - now
    if not smoke and len(hindsight) != 10:
        raise RuntimeError("The original ten vessel hindsight cases were not reproduced")
    table(data, "e1-exante-case-regret", exante_cases, latex=False)
    table(tables, "e1-exante-vessel", hindsight, columns=tuple(hindsight[0]) if hindsight else ("case",))
    expected = exante.expected_comparisons(exante_cases, seed, resamples, offered[splits[-1]])
    table(tables, "e1-expected-realised", expected)
    studies = list(figs.studies(seed))
    case = studies[1][0]
    now = perf_counter()
    e2, stable = figs.variance(case, seed, figures, smoke)
    table(tables, "e2-variance", e2)
    table(tables, "e2-stable-rank", stable)
    runtimes["e2"] = perf_counter() - now
    now = perf_counter()
    tornado, sobol = figs.sensitivity(case, seed, figures, smoke)
    table(tables, "e3-tornado", tornado)
    table(tables, "e3-sobol", sobol)
    runtimes["e3"] = perf_counter() - now
    now = perf_counter()
    case_rows, break_even, unknown, historical, choices = figs.case_outputs(studies, seed, settings, figures, smoke)
    bench, convergence = figs.runtime(case, seed, smoke)
    for name, rows in (("e5-cases", case_rows), ("e3-break-even", break_even), ("e5-unknown-costs", unknown),
                       ("e5-historical-conditional", historical), ("e5-rule-choices", choices), ("runtime", bench),
                       ("e5-suez-convergence", convergence)):
        table(tables, name, rows)
    runtimes["e5_and_runtime"] = perf_counter() - now
    if not smoke and output.resolve() == ROOT / "paper":
        results(ROOT / "docs/paper/RESULTS.md", summary, intervals, stable, checks, contrast, case_rows, break_even, bench,
                hindsight=hindsight, gains=e6_gain, contrasts=ablation[-1], frontier=frontier, r2_support=r2_support,
                cost_tails=cost_tails, choice_agreement=choice_agreement)
        update_threats(ROOT / "docs/paper/THREATS.md", e6_gain)
    manifest = {
        "gitSha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "seed": seed, "preregistrationHash": registration["registrationHash"],
        "followupRegistrationCommit": FOLLOWUP_REGISTRATION,
        "followupGateSha256": sha256(
            canonical_bytes(ROOT / "docs/DECISION_POLICY_GATE.md").split(E7_GATE_HEADING, 1)[0].rstrip(b"\n") + b"\n"
        ).hexdigest(),
        "mode": "tuning smoke" if smoke else "confirmatory", "evaluatedSplits": splits,
        "selected": settings, "bootstrapResamples": resamples,
        "r1R5ChoiceAgreement": choice_agreement,
        "seedDerivation": {
            "corpus": "vessel case seed; cargo case seed plus 100000; cargo mix [master,case,620]; hidden truth [master,case,1009]",
            "caseSobol": "[master,case,413]; Sobol replicate streams from [derived seed,stream]",
            "bootstrap": "E1 and R2 fallbacks [master,901,domainIndex]; E4 [master,904]; E6 [master,906,domainIndex]; ex-ante [master,907,domainIndex]; Pareto [master,908,domainIndex]; cost tails [master,909,domainIndex]",
            "e6Truth": "[master,caseSeed,1007] conditional closure; original [master,caseSeed,1009] cargo draws",
            "figures": "E5 cargo [master,510..513], E2 [master,520], E3 [master,521..522], E5 [master,530..533], runtime [master,540..542]",
        },
        "packages": {name: version(name) for name in ("numpy", "scipy", "matplotlib", "pydantic", "pandas")},
        "python": platform.python_version(), "platform": platform.platform(),
        "cpu": os.getenv("PROCESSOR_IDENTIFIER") or platform.processor() or platform.machine(),
        "logicalCpus": os.cpu_count(), "runtimeSeconds": {**runtimes, "total": perf_counter() - started},
        "r5Promotion": None if smoke else all(row["passes"] for row in checks),
        "artifacts": {str(file.relative_to(output)).replace("\\", "/"): sha256(file.read_bytes()).hexdigest()
                      for folder in (data, tables, figures) for file in sorted(folder.iterdir()) if file.is_file()},
    }
    (output / "RUN_MANIFEST.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{manifest['mode']} finished in {manifest['runtimeSeconds']['total']:.2f}s, manifest {output / 'RUN_MANIFEST.json'}")


if __name__ == "__main__":
    main()
