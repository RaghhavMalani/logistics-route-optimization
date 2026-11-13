# Paper v3 results

Decision results use synthetic voyages and illustrative contracts. The worst-case replay, leave-one-out tails, VaR backtest and point-only maxima reuse the audited feat/paper-analysis work at 69f3357. The sampler, margin, stress and rolling-calibration analyses follow [the preregistration](../DECISION_POLICY_GATE.md#paper-v3-follow-up-protocol).

## Worst-case replay

R3 and R4 reached their maximum on the same synthetic deadline case, **cargo-5136**. Both chose **Divert via Cape of Good Hope at 21.2 kn** (speed_up) at USD 899,672.74 realised cost. The cheapest realised option was **Continue current plan** (keep_plan) at USD 140,126.82. The difference was **USD 759,545.92**. The options arrived at 507.25 h and 259.88 h. The hidden closure lasted 111.1 h, with 41.2 h of backlog drainage.

Additional late penalties contributed USD 745,535.36 and fuel USD 14,032.76. The remaining components offset USD 22.20. All four consignments were late under both options and incurred higher penalties on the Cape diversion.

| Consignment | Goods | Extra late penalty ($) | Total difference ($) |
| --- | --- | --- | --- |
| CASE-CARGO-01 | Machine parts for scheduled assembly | 197,038.69 | 197,031.11 |
| CASE-CARGO-02 | Machine parts for scheduled assembly | 191,895.50 | 191,890.68 |
| CASE-CARGO-03 | Paint and varnish | 198,914.56 | 198,911.27 |
| CASE-CARGO-04 | Bulk mineral filler | 157,686.61 | 157,680.10 |

Ex ante, the model assigned **29.8634%** (156,570/524,288 futures) to regret at least as large, relative to the cheapest feasible option in each future. The probability that absolute chosen-option cost reached the *regret amount* was 100.00%. The probability of reaching the *realised chosen cost* was 85.62%.

The case contributes USD 98,865.14 to each rule's realised CVaR95, or **17.27% for R3** and **15.93% for R4**. Removing it leaves cargo-5123 as the maximum-regret case for both. [Replay](../../paper/tables/e1-worst-cargo-cases.csv), [Components](../../paper/tables/e1-worst-cargo-components.csv), [Consignments](../../paper/tables/e1-worst-cargo-consignments.csv), [CVaR weights](../../paper/tables/e1-worst-cargo-cvar-influence.csv).

## Realised cost tails

Realised CVaR95 is the mean of the upper 5% of realised total costs across cases, with fractional weight at the cutoff. Predictive CVaR is the upper-tail mean of the simulated cost distribution for an individual option and case. R3 uses predictive CVaR to select the option. The regret columns subtract each case's realised cost oracle. Brackets are 95% case-bootstrap intervals. Maximum regret has a case ID and a point value. The cargo R1 group includes R2 under either fallback and R5. R2 conditional uses only the cases where it selected an option.

### Synthetic cargo, all cases

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 182 | 20.88% [14.84%, 26.92%] | 44,395 [29,725, 52,470] | 89,251 (cargo-5139) | 346,464 [252,932, 422,922] |
| Time only | 182 | 20.88% [14.84%, 26.92%] | 44,395 [29,725, 52,470] | 89,251 (cargo-5139) | 346,464 [252,932, 422,922] |
| R1 group | 182 | 0.55% [0.00%, 1.65%] | 0 [0, 0] | 87,741 (cargo-5198) | 346,464 [252,704, 422,922] |
| R2 conditional | 111 | 0.00% [0.00%, 0.00%] | 0 [0, 0] | 0 (all 111 tied, IDs in CSV) | 128,526 [98,563, 168,053] |
| R3 | 182 | 4.40% [1.65%, 7.69%] | 0 [0, 0] | 759,546 (cargo-5136) | 572,489 [388,344, 730,451] |
| R4 | 182 | 5.49% [2.20%, 8.79%] | 0 [0, 874] | 759,546 (cargo-5136) | 620,786 [451,679, 745,111] |

### Synthetic cargo, excluding cargo-5136

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 181 | 20.99% [14.92%, 27.07%] | 44,487 [29,869, 52,509] | 89,251 (cargo-5139) | 347,153 [253,709, 424,161] |
| Time only | 181 | 20.99% [14.92%, 27.07%] | 44,487 [29,869, 52,509] | 89,251 (cargo-5139) | 347,153 [253,709, 424,161] |
| R1 group | 181 | 0.55% [0.00%, 1.66%] | 0 [0, 0] | 87,741 (cargo-5198) | 347,153 [253,627, 424,161] |
| R2 conditional | 111 | 0.00% [0.00%, 0.00%] | 0 [0, 0] | 0 (all 111 tied, IDs in CSV) | 128,526 [98,563, 168,053] |
| R3 | 181 | 3.87% [1.10%, 6.63%] | 0 [0, 0] | 651,588 (cargo-5123) | 516,677 [356,760, 639,788] |
| R4 | 181 | 4.97% [2.21%, 8.29%] | 0 [0, 515] | 651,588 (cargo-5123) | 568,485 [418,997, 668,782] |

### Synthetic vessel, illustrative $250/h conversion

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 190 | 1.58% [0.00%, 3.68%] | 0 [0, 0] | 16,850 (vessel-5015) | 72,409 [59,875, 83,235] |
| R1 | 190 | 1.58% [0.00%, 3.68%] | 0 [0, 0] | 16,850 (vessel-5015) | 72,409 [59,875, 83,235] |
| R3 | 190 | 13.16% [8.42%, 17.89%] | 39,512 [1,132, 48,285] | 104,250 (vessel-5046) | 92,547 [85,205, 98,141] |
| R4 | 190 | 10.53% [6.32%, 14.74%] | 19,292 [0, 47,192] | 89,175 (vessel-5076) | 92,447 [80,338, 105,611] |

[All cases and comparator rules](../../paper/tables/e1-cost-tails.csv), [Exclude cargo-5136 and include all comparator rules](../../paper/tables/e1-cost-tails-without-outlier.csv).

## Cargo VaR backtest

A violation means realised cost strictly exceeded the predicted VaR of the chosen option. The expected exceedance rates are 10% at VaR90 and 5% at VaR95. Kupiec's test checks unconditional exceedance frequency. Mean excess is conditional on a violation. The time-minimax incumbent has no predicted cost VaR for this comparison.

| Rule | Level | Exceedances | Observed | Kupiec p | Mean excess ($) |
| --- | --- | --- | --- | --- | --- |
| R1 | 90% | 15/182 | 8.24% | 0.416 | 47,196.10 |
| R1 | 95% | 9/182 | 4.95% | 0.973 | 45,582.64 |
| R2 conditional | 90% | 7/111 | 6.31% | 0.167 | 3,917.83 |
| R2 conditional | 95% | 4/111 | 3.60% | 0.478 | 5,724.89 |
| R3 | 90% | 16/182 | 8.79% | 0.580 | 44,347.48 |
| R3 | 95% | 9/182 | 4.95% | 0.973 | 45,582.64 |
| R4 | 90% | 15/182 | 8.24% | 0.416 | 28,816.72 |
| R4 | 95% | 8/182 | 4.40% | 0.703 | 27,242.14 |
| R5 | 90% | 15/182 | 8.24% | 0.416 | 47,196.10 |
| R5 | 95% | 9/182 | 4.95% | 0.973 | 45,582.64 |
| Time only | 90% | 17/182 | 9.34% | 0.765 | 42,213.72 |
| Time only | 95% | 9/182 | 4.95% | 0.973 | 45,935.90 |
| R2 → keep | 90% | 15/182 | 8.24% | 0.416 | 47,196.10 |
| R2 → keep | 95% | 9/182 | 4.95% | 0.973 | 45,582.64 |
| R2 → incumbent | 90% | 15/182 | 8.24% | 0.416 | 47,196.10 |
| R2 → incumbent | 95% | 9/182 | 4.95% | 0.973 | 45,582.64 |

Every p-value exceeds 0.05. The test has limited power with this synthetic sample and checks frequency only. [Summary](../../paper/tables/e1-cargo-var.csv), [Per-case backtest](../../paper/data/e1-cargo-var-cases.csv).

## Port-pressure and fallback wait sampler tails

The main inverse CDF puts mass at the outer knots. E1 holds waits at 0 h or 12 h beyond the knot probabilities. The variant extrapolates the adjacent slopes, floors wait at zero and bounds E7 pressure to [0, 100]. The comparisons keep the uniforms, outcomes and draw counts fixed.

Extrapolation changed **R3 on cargo-5046** from speed_up to keep_plan, moving regret from USD 376,572.97 to USD 0.00. It changed no E7 choices in either forecast arm. Recalibrating with extrapolated tails also changed no E7 choices.

| Comparison | Rule | Switches | Mean regret change ($) [95% CI] |
| --- | --- | --- | --- |
| E1 fallback tails | R1 | 0/182 | 0.00 [0.00, 0.00] |
| E7 base pressure tails | R1 | 0/182 | 0.00 [0.00, 0.00] |
| E7 calibrated pressure tails | R1 | 0/182 | 0.00 [0.00, 0.00] |
| E7 recalibration with extrapolation | R1 | 0/182 | 0.00 [0.00, 0.00] |
| E1 fallback tails | R3 | 1/182 | -2,069.08 [-6,207.25, 0.00] |
| E7 base pressure tails | R3 | 0/182 | 0.00 [0.00, 0.00] |
| E7 calibrated pressure tails | R3 | 0/182 | 0.00 [0.00, 0.00] |
| E7 recalibration with extrapolation | R3 | 0/182 | 0.00 [0.00, 0.00] |
| E1 fallback tails | R4 | 0/182 | 0.00 [0.00, 0.00] |
| E7 base pressure tails | R4 | 0/182 | 0.00 [0.00, 0.00] |
| E7 calibrated pressure tails | R4 | 0/182 | 0.00 [0.00, 0.00] |
| E7 recalibration with extrapolation | R4 | 0/182 | 0.00 [0.00, 0.00] |

### E1 clamped

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| R1 | 182 | 0.55% [0.00%, 1.65%] | 0 [0, 0] | 87,741 (cargo-5198) | 346,464 [253,643, 422,609] |
| R3 | 182 | 4.40% [1.65%, 7.69%] | 0 [0, 0] | 759,546 (cargo-5136) | 572,489 [389,373, 734,555] |
| R4 | 182 | 5.49% [2.20%, 8.79%] | 0 [0, 874] | 759,546 (cargo-5136) | 620,786 [452,823, 749,160] |

### E1 extrapolated

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| R1 | 182 | 0.55% [0.00%, 1.65%] | 0 [0, 0] | 87,741 (cargo-5198) | 346,464 [253,643, 422,609] |
| R3 | 182 | 3.85% [1.65%, 6.59%] | 0 [0, 0] | 759,546 (cargo-5136) | 570,003 [375,098, 734,182] |
| R4 | 182 | 5.49% [2.20%, 8.79%] | 0 [0, 874] | 759,546 (cargo-5136) | 620,786 [452,823, 749,160] |

[Full E1 and E7 tails](../../paper/tables/v3-sampler-tails.csv), [Paired comparisons](../../paper/tables/v3-sampler-comparisons.csv), [Choices by case](../../paper/data/v3-sampler-cases.csv).

## E7 decision margins and stress grid

The margin is runner-up minus winning expected cost in the original arm. Expected wait cost is full cost minus the same option repriced with berth exposure removed. Its share divides by full expected cost. There were 181 positive margins, 0 ties and 1 case with only one option. The median margin was USD 21,371.38. Median wait share was 0.304% before recalibration and 0.309% after. The median original cargo share was 67.80%. Among the 264 of 612 options with positive marginal closure cost, the median closure share was 5.95%. The all-option median closure share was zero. Closure and wait effects can interact.

| Largest option change divided by the original R1 margin | Median | p90 | Maximum |
| --- | --- | --- | --- |
| Absolute expected wait-cost change | 0.0372% | 0.6472% | 23.3395% |
| Wait-cost change relative to the winner | 0.0183% | 0.4196% | 21.9766% |

No recalibration perturbation crossed an observed choice margin. [Summary](../../paper/tables/v3-margin-summary.csv), [Margins by case](../../paper/data/v3-margin-cases.csv), [Option costs and wait shares](../../paper/data/v3-margin-options.csv).

Stress cells scale the static half-widths by k and wait slope by m. All cells reuse the median, uniforms and outcomes. R1 stayed fixed. R3 first met 1% at **(3, 1)** under the prespecified order of increasing k × m, then smaller m. It changed **2/182 choices (1.10%)**. The cell (1.5, 2) has the same product and also met 1%. Neither rule reached 5%. The largest R3 change was 4/182 (2.20%).

| Width k | Slope m | R1 switches | R1 Δ regret ($) [95% CI] | R3 switches | R3 Δ regret ($) [95% CI] |
| --- | --- | --- | --- | --- | --- |
| 1.0 | 1 | 0 | 0.00 [0.00, 0.00] | 0 | 0.00 [0.00, 0.00] |
| 1.0 | 2 | 0 | 0.00 [0.00, 0.00] | 1 | 482.09 [0.00, 1,446.27] |
| 1.0 | 4 | 0 | 0.00 [0.00, 0.00] | 2 | -1,586.99 [-6,207.25, 1,446.27] |
| 1.5 | 1 | 0 | 0.00 [0.00, 0.00] | 0 | 0.00 [0.00, 0.00] |
| 1.5 | 2 | 0 | 0.00 [0.00, 0.00] | 2 | -1,586.99 [-6,207.25, 1,446.27] |
| 1.5 | 4 | 0 | 0.00 [0.00, 0.00] | 3 | -5,167.14 [-14,878.62, 964.18] |
| 2.0 | 1 | 0 | 0.00 [0.00, 0.00] | 1 | 482.09 [0.00, 1,446.27] |
| 2.0 | 2 | 0 | 0.00 [0.00, 0.00] | 2 | -1,586.99 [-6,207.25, 1,446.27] |
| 2.0 | 4 | 0 | 0.00 [0.00, 0.00] | 4 | -5,138.91 [-14,822.65, 992.41] |
| 3.0 | 1 | 0 | 0.00 [0.00, 0.00] | 2 | -1,586.99 [-6,207.25, 1,446.27] |
| 3.0 | 2 | 0 | 0.00 [0.00, 0.00] | 3 | -5,167.14 [-14,878.62, 964.18] |
| 3.0 | 4 | 0 | 0.00 [0.00, 0.00] | 4 | -5,138.91 [-14,822.65, 992.41] |
| 5.0 | 1 | 0 | 0.00 [0.00, 0.00] | 2 | -1,586.99 [-6,207.25, 1,446.27] |
| 5.0 | 2 | 0 | 0.00 [0.00, 0.00] | 3 | -5,167.14 [-14,878.62, 964.18] |
| 5.0 | 4 | 0 | 0.00 [0.00, 0.00] | 4 | -5,138.91 [-14,822.65, 992.41] |

[Grid CSV](../../paper/tables/v3-stress-grid.csv), [Thresholds](../../paper/tables/v3-stress-thresholds.csv), [Case-level choices](../../paper/data/v3-stress-cases.csv).

## Forecast calibration and interval score

Table I's benchmark GBM has MAE 6.2494. E7 refits at an earlier cutoff (MAE 6.3985), then holds that median fixed. Static and rolling calibration improved pooled coverage and interval scores over the base at every level. Static scored best at all three levels, and all methods still under-covered. Base coverage in the calibration block was 50.10%, 78.63% and 87.51%. Lower test coverage and narrower test bands indicate a change in interval fit across blocks. Overlapping multi-day targets and date-only availability limit exchangeability and operational interpretation.

| Nominal | Method | Coverage | Width | Interval score |
| --- | --- | --- | --- | --- |
| 50% | Base | 37.79% | 7.58 | 21.74 |
| 50% | Static | 38.87% | 7.96 | 21.64 |
| 50% | Rolling | 38.57% | 7.84 | 21.67 |
| 80% | Base | 72.14% | 18.03 | 31.53 |
| 80% | Static | 75.12% | 19.32 | 31.05 |
| 80% | Rolling | 73.80% | 18.76 | 31.27 |
| 90% | Base | 84.60% | 23.88 | 38.12 |
| 90% | Static | 89.37% | 26.82 | 37.23 |
| 90% | Rolling | 86.88% | 25.18 | 37.92 |

Widths and scores are in index points. The August test origins use static offsets. Later months use a 48-day rolling origin window and targets dated before the update. [All leads and pooled results](../../paper/tables/v3-forecast-intervals.csv), [Calibration and test blocks](../../paper/tables/v3-forecast-shift.csv), [Offsets and eligibility dates](../../paper/tables/v3-rolling-offsets.csv), [Row-level intervals](../../paper/data/v3-rolling-predictions.csv).

### Coverage, width and interval score by lead

Each method cell reports coverage, mean width and mean interval score, in that order.

| Nominal | Lead (days) | Base | Static | Rolling |
| --- | --- | --- | --- | --- |
| 50% | 1 | 39.58% / 4.96 / 12.57 | 39.58% / 4.96 / 12.57 | 39.79% / 4.99 / 12.57 |
| 50% | 2 | 40.60% / 6.13 / 15.82 | 40.60% / 6.13 / 15.82 | 40.60% / 6.13 / 15.82 |
| 50% | 3 | 38.60% / 7.13 / 18.90 | 39.25% / 7.33 / 18.86 | 38.82% / 7.18 / 18.90 |
| 50% | 4 | 39.86% / 7.68 / 20.63 | 39.86% / 7.68 / 20.63 | 39.86% / 7.68 / 20.63 |
| 50% | 5 | 38.43% / 8.02 / 22.88 | 40.97% / 8.51 / 22.78 | 39.12% / 8.14 / 22.87 |
| 50% | 6 | 34.76% / 8.44 / 24.86 | 35.71% / 8.78 / 24.76 | 35.24% / 8.53 / 24.84 |
| 50% | 7 | 36.27% / 8.69 / 26.64 | 37.50% / 9.32 / 26.48 | 37.50% / 9.24 / 26.50 |
| 50% | 8 | 34.85% / 8.59 / 26.46 | 36.87% / 9.44 / 26.22 | 36.36% / 9.27 / 26.26 |
| 50% | 9 | 36.20% / 8.47 / 26.17 | 38.80% / 9.36 / 25.95 | 39.06% / 9.40 / 25.94 |
| 50% | 10 | 37.63% / 8.52 / 25.97 | 38.98% / 9.11 / 25.83 | 38.71% / 8.90 / 25.88 |
| 80% | 1 | 74.79% / 11.80 / 18.09 | 74.79% / 11.80 / 18.09 | 75.00% / 11.82 / 18.10 |
| 80% | 2 | 75.64% / 13.95 / 22.98 | 75.64% / 13.95 / 22.98 | 75.64% / 13.95 / 22.98 |
| 80% | 3 | 75.66% / 16.69 / 26.83 | 75.66% / 16.69 / 26.83 | 75.66% / 16.69 / 26.83 |
| 80% | 4 | 75.00% / 18.01 / 29.96 | 77.25% / 19.18 / 29.73 | 76.13% / 18.64 / 29.88 |
| 80% | 5 | 73.15% / 19.24 / 33.02 | 77.55% / 20.88 / 32.59 | 74.07% / 19.65 / 33.05 |
| 80% | 6 | 69.76% / 20.09 / 35.95 | 72.38% / 21.48 / 35.32 | 70.71% / 20.68 / 35.69 |
| 80% | 7 | 67.65% / 20.85 / 39.32 | 74.02% / 23.19 / 38.17 | 71.32% / 22.36 / 38.57 |
| 80% | 8 | 67.93% / 20.72 / 38.52 | 73.48% / 22.46 / 37.72 | 71.97% / 22.03 / 37.91 |
| 80% | 9 | 68.49% / 20.57 / 37.87 | 76.30% / 23.95 / 36.73 | 73.96% / 22.64 / 37.21 |
| 80% | 10 | 71.24% / 20.57 / 38.06 | 73.66% / 22.51 / 37.31 | 72.58% / 21.84 / 37.57 |
| 90% | 1 | 86.04% / 15.53 / 21.96 | 86.04% / 15.53 / 21.96 | 86.04% / 15.56 / 21.99 |
| 90% | 2 | 84.62% / 18.10 / 27.93 | 88.68% / 20.27 / 27.20 | 86.32% / 18.80 / 27.96 |
| 90% | 3 | 87.50% / 21.68 / 33.33 | 89.25% / 22.93 / 33.12 | 88.16% / 21.98 / 33.43 |
| 90% | 4 | 86.26% / 23.97 / 36.91 | 88.96% / 26.38 / 36.31 | 86.71% / 24.55 / 37.16 |
| 90% | 5 | 85.19% / 25.50 / 40.65 | 89.35% / 29.18 / 39.54 | 86.11% / 26.67 / 40.76 |
| 90% | 6 | 84.52% / 26.98 / 42.38 | 92.14% / 31.58 / 41.31 | 86.43% / 28.61 / 42.43 |
| 90% | 7 | 82.35% / 27.72 / 47.40 | 88.48% / 31.53 / 45.66 | 86.03% / 29.98 / 46.34 |
| 90% | 8 | 83.08% / 27.54 / 46.12 | 90.15% / 31.71 / 44.54 | 85.86% / 29.48 / 45.53 |
| 90% | 9 | 83.85% / 27.40 / 45.42 | 90.36% / 31.26 / 44.50 | 90.10% / 30.06 / 44.81 |
| 90% | 10 | 81.45% / 27.41 / 45.13 | 91.13% / 31.84 / 43.82 | 87.37% / 29.84 / 44.52 |

## Build and revision record

The IEEE conference PDF has **six manuscript pages and one reference-only page**. The build resolved all citations and cross-references and produced zero overfull boxes. All four figures are vector artwork. Tectonic emits startup font fallback warnings before the manuscript's explicit font setup. The PDF was rendered and inspected. The numeric ledger verified **333 claims** against committed evidence. The build audit also verified 135 manifest hashes, recomputed 99 forecast interval rows and 16 VaR results, and checked all 30 rule-by-stress-cell paired intervals and the 182 margin records.

The bibliography contains **26 verified references**, including all 17 from v2 and nine additions. Vovk, Gammerman and Shafer was verified and omitted for scope. The Efron and Tibshirani publisher page could not be independently opened during the check. Bickel and Freedman provides the directly relevant result about maxima. The manuscript retains the repository URL and includes a source TODO for the venue's anonymisation policy. [Reference audit](REFS_CHECK.md), [Numbered changes and claims narrowed or removed](CHANGES.md).

R1 reduced mean cargo cost regret by USD 9,120.66 [6,365.86, 12,046.80] and increased mean time regret by 70.75 h [51.07, 91.07] versus the incumbent. Both paired Wilcoxon tests yielded p = 1.70e-10. R1, R2 under either fallback and R5 chose the same options in all 182 cargo cases. When time-only cost more, which occurred in 22.53% of the pairs, it cost USD 40,486.81 more on average [33,841.17, 47,057.05]. The hybrid failed vessel promotion. It captured 0/5 beneficial validation interventions and 0/10 on test, below the 50% gate. [Paired regret](../../paper/tables/e1-paired.csv), [E4 conditional cost](../../paper/tables/e4-cargo-blind.csv), [Gate outcomes](../../paper/tables/r5-promotion.csv).

## Abstract

Voyage planners need to know whether better uncertainty estimates change route and speed choices when delays carry cargo costs. Across 12 Indian ports, gradient boosting with traffic history and calendar features had the lowest benchmark mean absolute error (6.2494 index points). At nominal 80% in the forecast-to-decision experiment, static conformal recalibration increased coverage from 72.14% to 75.12%. Monthly rolling calibration improved on the base forecast but scored worse than static calibration. On synthetic voyages with illustrative cargo contracts, expected-cost selection cut mean cost regret by USD 9,120.66 versus the time-based incumbent while increasing mean time regret by 70.75 h. Two risk-averse rules shared one USD 759,546 regret outlier driven by late-delivery penalties. Choices were insensitive to recalibration because changes in expected berth-wait cost were small relative to the decision margins. In the stress grid, the predictive CVaR rule first switched at least 1% of choices at triple interval width with the original wait slope. The expected-cost rule stayed fixed across the grid.
