# IEEE paper v2 to v3 changes

The title and author list carry forward from v2. The paper now gives the time cost beside the synthetic cargo cost gain, distinguishes predictive and realised tails, and tests how much forecast changes can move decisions. The [full v3 report](V3_RESULTS.md) contains the numerical tables and the final abstract.

| Brief item | Revision |
|---|---|
| A1 | Reused the audited worst-case replay and leave-one-out comparison from feat/paper-analysis at 69f3357. Added options, component costs, consignment penalties, ex-ante probabilities and the case's contribution to both realised CVaRs. |
| A2 | Reused the chosen-option VaR90 and VaR95 replays, including both R2 fallbacks, the time-only rule, counts, Kupiec p-values and conditional mean excess. |
| A3 | Reused the point-only maxima and case IDs. Retained intervals on p90, realised CVaR95 and the regret exceedance probability. Updated the supplementary Methods, Results and Threats. |
| A4 | Added a Results subsection and compact cargo/vessel table. Defined predictive CVaR within an option and case and realised CVaR across cases. |
| B5 | Specified exactly how the inverse CDF clamps. Preregistered and replayed linear extrapolation on the original E1 futures and both E7 forecast arms. |
| C6 | Measured R1 runner-up margins and option-level wait shares. Reported the absolute and relative wait-cost changes divided by each margin. |
| C7 | Preregistered the width and wait-slope multipliers and tie-break order. Added the switch grid, threshold results and paired regret intervals. |
| C8 | Replaced the unexplained null with the observed scale of wait costs and the threshold at which R3 changes choices. Scoped closure to exposed options. |
| D9 | Compared the calibration and test blocks and added a past-only monthly rolling variant. Recorded each update's eligible dates and all lead-level widths and coverage. |
| D10 | Added the interval score by lead and nominal level for base, static and rolling calibration. The rolling variant improved on base and trailed static on pooled scores. |
| D11 | Put the later benchmark GBM MAE alongside the earlier E7 refit MAE. Used only the E7 coverage comparison in the abstract. |
| E12 | Rewrote the abstract in 162 words. Paired time and cost regret, identified the late-penalty outlier and reported the E7 threshold. |
| E13 | Added a single gap paragraph and mapped the contribution and Results text to RQ1 through RQ3. |
| E14 | Defined the robust incumbent as time-minimax regret over FIZZLE, SHORT, BASE and LONG with intervention and evidence checks. |
| E15 | Applied the positive-part operator to lateness in the cargo loss equation. |
| E16 | Collapsed R1, R2 with either fallback and R5 into one cargo row based on exact choice agreement. Retained R2 conditional. Added synthetic vessel regret rows for incumbent, R1, R3 and R4. |
| E17 | Renamed the E6 paper result R1 and gave fuel-shock retention its own numeric key. The archived E6 CSV retains its original name. |
| E18 | Reported the two-sided paired Wilcoxon p-values for cargo time and cost regret. |
| E19 | Reported the conditional extra time-only cost with its 95% case-bootstrap interval. |
| E20 | Added examined-date reuse, synthetic forecast assignment, the vessel conversion and sampler-tail assumptions to Threats. |
| E21 | Rewrote internal terminology in terms of eligible cases, comparable outcomes, evidence checks and matched rule choices. |
| E22 | Retained the 17 verified v2 references and added nine across the five strands. The [reference audit](REFS_CHECK.md) records the omitted candidates. |
| E23 | Linked the repository. Added a source TODO to confirm review policy and anonymise if needed. |
| E24 | Exempted whitelisted algebraic constants inside equations. Outcome numbers, protocol values and displayed case IDs keep numeric ledger entries. |
| Build | Verified six body pages plus a reference-only page, vector figures, bibliography resolution and no overfull boxes. Kept the tornado and case details in the main PDF because it fits. |

## Claims narrowed, replaced or removed

- The abstract drops the benchmark's 70.07% coverage and uses E7's 72.14% to 75.12% comparison on the fixed refit. The 6.2494 and 6.3985 MAEs have separate fit cutoffs. The abstract also drops the 6.35% relative MAE improvement over persistence to focus on the calibration question. The paper retains the underlying benchmark table.
- The abstract no longer leads with E6 stress retention or the Suez stable-ranking and standard-error ratios. The E6 table retains the stress results and the numerical-precision subsection retains the Suez sample counts and standard-error ratio. The abstract moves the cargo gain confidence interval to the detailed results and pairs the gain with the time penalty.
- The zero-switch finding now refers to ordinary recalibration on the frozen E7 pairs. R1 stayed fixed in the entire stress grid. R3 crossed 1% at the stated perturbation, and some smaller tested perturbations switched fewer than 1%. These are tested grid cells rather than a general sensitivity threshold.
- The revised interpretation attributes the E7 result to small changes in expected wait cost relative to the original margins. Cargo dominates the median option cost. Closure adds cost on exposed options. The median closure share across all options is zero, so the study does not support a blanket statement that closure dominates every option.
- Conformal coverage claims are empirical. The static and rolling variants still under-cover. Rolling coverage and scores trail static at every pooled level. Shift between blocks, overlapping outcomes and publication timing limit the coverage interpretation.
- The original discussion of the R3 and R4 realised tail becomes a cross-case comparison, with a leave-one-out check. A larger realised CVaR describes outcomes across cases and cannot by itself diagnose predictive CVaR. The VaR backtest measures marginal exceedance frequency and has limited power for rare events.
- Maxima no longer carry ordinary bootstrap intervals. The remaining tail summaries retain intervals. Identical R1, R2-with-fallback and R5 choices count as one cargo cost-objective result. The failed vessel promotion remains reported.
- Endpoint clamping can affect predictive risk estimates. The paper tests one alternative and reports one E1 R3 switch and the E7 null. No directional claim about bias in every VaR or CVaR estimate is made.
- E7 is a synthetic propagation experiment, using unrelated ports and dates and an assumed wait function. The vessel dollar values use a time proxy. Neither supports an operational savings estimate or a real port-to-voyage linkage claim.

## v3 to v3.1 and the regime ablation

The [v3.1 report](V31_RESULTS.md) gives the final page counts, exact abstract,
system status and numerical comparisons. The [supplement](supplement.pdf)
contains the figures and tables moved from the manuscript.

| Item | Change |
| --- | --- |
| Polish 1 | Removed the bibliography page break, consolidated vessel results with the tail discussion, and moved the tornado, robustness and full stress tables to the supplement. |
| Polish 2–3 | Removed internal experiment labels, ordered the results by question, restored the contributions and roadmap, and added the Sobol precision result to the abstract. |
| Polish 4 | Quantified the expected and tail wait-cost changes on the original draws and separated the zero-floor effect from the unclipped mean. Documented the fixed-median limitation. |
| Polish 5–7 | Gave calibration-to-test coverage pairs, expected and observed VaR failures, and the conditional R2 zero-regret footnote. |
| Polish 8–10 | Reworked the discussion, restored the Suez offline range, stated residual undercoverage and cited the verified percentile bootstrap reference. |
| Polish 11–12 | Built and checked the supplement and clarified the early-panel fill and sampling method. |
| Regime 1–2 | Committed the forecast protocol before scoring, ran the matched GBM ablation, and published the forecasts, contrasts and regime diagnostics. |
| Regime 3 | Optional TFT omitted. |
| Regime 4–8 | Added the status diagram and table, causal HMM terminology, paired Table I rows and result, verified HMM and Q-learning references, and proposed follow-up work. |
| Regime 9 | Verified the IEEE page target and compiled both PDFs. The main and supplemental ledgers verify all displayed table and prose numbers against committed evidence. |

## v3.1 to v3.3

| Item | Change |
| --- | --- |
| 1 | Verified case-level time-only agreement, Wilcoxon sign counts and shared realised CVaR support. Explained all three patterns in the paper and table notes. |
| 2 | Made the risk-rule trade-off explicit. The observed means rose, fewer cases crossed the regret threshold, and the shared maximum was an anticipated tail outcome under the model. |
| 3 | Reported the cargo R1 unnecessary-intervention rate and denominator. |
| 4 | Standardised displayed precision and retained exact source values in both numeric ledgers. |
| 5 | Stated the direction of the regime ablation and added the outcome to the abstract. |
| 6 | Numbered the system-components table and updated table references. |
| 7 | Fixed the CLI typography, removed the stray period and protected bibliography capitalisation. |
| 8 | Bounded the null to the closure-centred corpus and illustrative wait map. Offered three titles for approval. |
| 9 | Estimated the port-only follow-up using official detention statistics. No new experiment was run. |
| 10–11 | Tested the Pareto figure in the main paper and kept it in the supplement to meet the page target. Verified manuscript and reference page counts separately. |

[Full v3.3 review](V33_REVIEW.md).
