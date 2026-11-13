# Paper v3.1 report

The regime protocol was committed before scoring at **125311703b5f2e591960a6f62d4193b8cac971d3**. The single completed run used seed **20261112**, and its results were committed at **e8ddc4d**. An earlier CLI attempt stopped at argument validation. The two GBM arms share all 4,260 port/origin/target/lead rows. The refit reproduced the frozen baseline predictions, and paired intervals use 10-day origin blocks. Dates are the available chronology proxy. The test period had already been examined. [Protocol](../FORECAST_PROTOCOL.md), [Run manifest](../../paper/RUN_MANIFEST.json).

The optional TFT arm was **not run**. The manuscript records TFT as implemented. No legacy TFT metrics appear in the paper.

## Matched regime ablation

Differences are regime minus baseline, in percentage points for coverage and in index points otherwise. Lower MAE and interval scores are better. The preregistered joint criterion failed. The MAE interval includes zero and the static 80% interval-score difference is positive throughout its interval.

| Band | Nominal | Metric | Baseline | Regime | Difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| point | — | MAE | 6.399 | 6.427 | 0.029 [-0.034, 0.119] |
| raw | 50% | Coverage (%) | 37.793 | 38.873 | 1.080 [-0.203, 2.419] |
| raw | 50% | Width | 7.581 | 7.924 | 0.343 [-0.055, 0.649] |
| raw | 50% | Interval score | 21.737 | 21.524 | -0.213 [-0.614, 0.153] |
| raw | 80% | Coverage (%) | 72.136 | 72.113 | -0.023 [-1.076, 1.186] |
| raw | 80% | Width | 18.032 | 18.106 | 0.074 [-0.053, 0.251] |
| raw | 80% | Interval score | 31.533 | 32.134 | 0.601 [0.138, 1.101] |
| raw | 90% | Coverage (%) | 84.601 | 81.972 | -2.629 [-3.956, -1.199] |
| raw | 90% | Width | 23.882 | 22.455 | -1.426 [-1.808, -0.939] |
| raw | 90% | Interval score | 38.120 | 39.571 | 1.451 [0.619, 2.136] |
| static | 50% | Coverage (%) | 38.873 | 40.563 | 1.690 [0.132, 3.347] |
| static | 50% | Width | 7.955 | 8.393 | 0.438 [0.037, 0.745] |
| static | 50% | Interval score | 21.642 | 21.426 | -0.216 [-0.615, 0.150] |
| static | 80% | Coverage (%) | 75.117 | 74.977 | -0.141 [-0.798, 0.692] |
| static | 80% | Width | 19.316 | 19.287 | -0.029 [-0.170, 0.175] |
| static | 80% | Interval score | 31.051 | 31.681 | 0.630 [0.198, 1.136] |
| static | 90% | Coverage (%) | 89.366 | 87.629 | -1.737 [-2.875, -0.643] |
| static | 90% | Width | 26.820 | 26.035 | -0.785 [-1.133, -0.356] |
| static | 90% | Interval score | 37.227 | 37.735 | 0.507 [0.068, 0.858] |

[All arm metrics and paired intervals by lead](../../paper/tables/regime-ablation.csv). The earlier-cutoff arms appear together in Table I, separately from the later benchmark.

## Regime skill and duration

| Lead (days) | Model | Rows | Events | Brier | Log loss |
| --- | --- | --- | --- | --- | --- |
| 1 | persistence | 480 | 14 | 0.02664 | 0.13450 |
| 1 | climatology | 480 | 14 | 0.03267 | 0.16241 |
| 1 | plainHMM | 480 | 14 | 0.04882 | 0.19135 |
| 1 | dwellHMM | 480 | 14 | 0.04493 | 0.18281 |
| 7 | persistence | 408 | 13 | 0.04574 | 0.22404 |
| 7 | climatology | 408 | 13 | 0.03482 | 0.16830 |
| 7 | plainHMM | 408 | 13 | 0.04824 | 0.20411 |
| 7 | dwellHMM | 408 | 13 | 0.04067 | 0.18412 |

The empirical-dwell HMM improved on the plain HMM at both leads. Persistence scored best at one day and training climatology at seven days. There were seven eligible high-pressure spells, including six completed spells and one right-censored spell. No spells carried into the test block. The completed-spell remaining-time MAE was **1.484 days** for the geometric HMM and **0.644 days** for the empirical-dwell HMM. Mean signed errors were **+1.035** and **+0.096 days**. Six completed spells support a descriptive comparison. [Skill](../../paper/tables/regime-skill.csv), [Duration](../../paper/tables/regime-duration.csv), [Spell records](../../paper/data/regime-spells.csv).

## System status

| Component | Role | Status | Evidence |
| --- | --- | --- | --- |
| GBM and conformal | Forecast | Evaluated | Chronological held-out test |
| HMM with empirical dwell-time estimates | Regime features | Evaluated | Matched ablation, exceedance and duration checks |
| TFT | Forecast | Implemented | Optional training path |
| Cost model, R1–R5, robust incumbent | Cargo decisions | Evaluated | Frozen synthetic case splits |
| WAIT | Value of information | Implemented | Conditional wait-versus-act calculation |
| Masked tabular Q-learning | Port-twin berth allocation | Evaluated in simulation | Test mean reward −211.99 vs −179.31 for arrival lookahead on 100 episodes. Rejected for promotion. |
| Source specialists | Evidence handling | Implemented | Rule-routed, permission-scoped deterministic tools with provenance. No language model call. |
| Satellite-AIS daily aggregates | Port activity | Implemented | Daily port calls |
| Scene SAR and optical ship detection | Detection | Proposed | Future work |
| HMM-driven Monte Carlo | Scenario sampling | Proposed | Future work |
| Voyage RL (R6) | Sequential voyage policy | Proposed | Future work |

## v3.1 wait mechanism

The table uses the original wait slope. Costs are median absolute changes across 612 options, relative to the calibrated baseline. Raw wait and the zero-floor correction are signed changes in mean hours before option exposure. The CVaR column reports the median absolute change in the contribution of berth wait to total-cost CVaR.

| Width multiplier | Mean wait cost ($) | Tail wait cost ($) | Total CVaR ($) | Raw wait (h) | Floor (h) |
| --- | --- | --- | --- | --- | --- |
| 1.0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 1.5 | 36 | 188 | 58 | 0.00 | 0.41 |
| 2.0 | 78 | 376 | 123 | -0.06 | 0.91 |
| 3.0 | 167 | 729 | 270 | -0.30 | 1.99 |
| 5.0 | 264 | 1,087 | 461 | -1.58 | 3.99 |

At triple width the floor added 1.99 hours while the unclipped linear wait mean fell 0.30 hours. The floor more than offset the asymmetry and bounded-pressure effect. The wait-attributed tail cost moved more than the mean. R1 stayed fixed across the stress grid, and the fixed-median grid leaves median bias untested. [All width/slope cells](../../paper/tables/v31-wait-mechanism.csv).

## Build and document changes

- Before: seven total pages, with references on their own seventh page. After: seven total pages. The body ends on page six and references flow across the end of page six and page seven. The explicit bibliography page break was removed and the final-page column break was rechecked.
- The vessel time comparison is stated alongside the tail table. The supplement carries the tornado, hidden-outcome retention table, full stress grid, wait decomposition, forecast MAE plot, cargo frontier and Suez precision plot. It also contains the promised per-lead calibration, both VaR backtests with exceedance sizes, tail-metric CIs with and without the outlier, and regime skill and duration.
- Both PDFs used the same LaTeX pipeline and vector figures. Neither has overfull boxes or unresolved references. Tectonic emitted startup font fallback messages and an underfull vertical box in the main paper. The 29 reference entries match the audit.
- The abstract restores the measured Sobol standard-error result and remains under 200 words. The manuscript states both the time cost and residual undercoverage. [Changes](CHANGES.md), [References](REFS_CHECK.md).

## Abstract

Voyage planners need to know whether better uncertainty estimates change route and speed choices when delays carry cargo costs. Across 12 Indian ports, gradient boosting with traffic history and calendar features had the lowest benchmark mean absolute error (6.2494 index points). At nominal 80% in the forecast-to-decision experiment, static conformal recalibration increased coverage from 72.14% to 75.12%. Monthly rolling calibration improved on the base forecast but scored worse than static calibration. On synthetic voyages with illustrative cargo contracts, expected-cost selection cut mean cost regret by USD 9,120.66 versus the time-based incumbent while increasing mean time regret by 70.75 h. Two risk-averse rules shared one USD 759,546 regret outlier driven by late-delivery penalties. In a synthetic Suez case, shared scrambled Sobol draws reduced the cost-gap standard error by a factor of 11.7 versus independent draws. Choices were insensitive to recalibration because changes in expected berth-wait cost were small relative to the decision margins. In the stress grid, the predictive CVaR rule first switched at least 1% of choices at triple interval width with the original wait slope. The expected-cost rule stayed fixed across the grid.
