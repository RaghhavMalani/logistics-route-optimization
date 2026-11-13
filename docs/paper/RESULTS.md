# Cargo risk study results

The [v3 report](V3_RESULTS.md) collects the follow-up results. The vessel corpus uses a synthetic USD 250/h proxy. The cargo corpus prices fictional terms. Intervals on policy differences use paired case bootstrap resampling and describe this case-generating design. See [methods](METHODS.md) and [threats to validity](THREATS.md).

## E1 · Held-out policy comparison

| Corpus | Policy | Scored | Time regret mean / p90 (h) | Cost regret mean / p90 (USD) | Δ mean time [95% CI] | Δ mean cost [95% CI] | Act-best captures |
|---|---|---:|---:|---:|---:|---:|---:|
| vessel | current_plan | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L2) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L6) | 0/10 [E1](../../paper/tables/e1-policy.csv#L2) |
| vessel | heuristic | 190/200 | 70.43 / 365.45 | 17608.29 / 91362.50 | 69.38 [49.34, 91.18] [Δ](../../paper/tables/e1-paired.csv#L16) | 17,346.18 [12,335.22, 22,795.00] [Δ](../../paper/tables/e1-paired.csv#L20) | 6/10 [E1](../../paper/tables/e1-policy.csv#L3) |
| vessel | portwatch_balanced | 190/200 | 12.14 / 42.18 | 3034.47 / 10545.00 | 11.09 [8.71, 13.63] [Δ](../../paper/tables/e1-paired.csv#L30) | 2,772.37 [2,176.31, 3,407.25] [Δ](../../paper/tables/e1-paired.csv#L34) | 7/10 [E1](../../paper/tables/e1-policy.csv#L4) |
| vessel | portwatch_robust | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L44) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L48) | 0/10 [E1](../../paper/tables/e1-policy.csv#L5) |
| vessel | R1 | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L58) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L62) | 0/10 [E1](../../paper/tables/e1-policy.csv#L6) |
| vessel | R2 | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L72) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L76) | 0/10 [E1](../../paper/tables/e1-policy.csv#L7) |
| vessel | R3 | 190/200 | 30.28 / 158.05 | 7569.74 / 39512.50 | 29.23 [17.69, 41.89] [Δ](../../paper/tables/e1-paired.csv#L86) | 7,307.63 [4,423.37, 10,472.63] [Δ](../../paper/tables/e1-paired.csv#L90) | 3/10 [E1](../../paper/tables/e1-policy.csv#L8) |
| vessel | R4 | 190/200 | 22.17 / 77.17 | 5541.71 / 19292.50 | 21.12 [11.91, 31.55] [Δ](../../paper/tables/e1-paired.csv#L100) | 5,279.61 [2,976.39, 7,887.39] [Δ](../../paper/tables/e1-paired.csv#L104) | 3/10 [E1](../../paper/tables/e1-policy.csv#L9) |
| vessel | R5 | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L114) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L118) | 0/10 [E1](../../paper/tables/e1-policy.csv#L10) |
| vessel | time_only | 190/200 | 1.05 / 0.00 | 262.11 / 0.00 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L128) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L132) | 0/10 [E1](../../paper/tables/e1-policy.csv#L11) |
| cargo | current_plan | 182/200 | 0.44 / 0.00 | 9602.75 / 44394.61 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L142) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L146) | 0/42 [E1](../../paper/tables/e1-policy.csv#L12) |
| cargo | heuristic | 182/200 | 79.26 / 403.38 | 56180.64 / 73954.15 | 78.82 [56.04, 103.90] [Δ](../../paper/tables/e1-paired.csv#L156) | 46,577.89 [20,930.73, 77,354.09] [Δ](../../paper/tables/e1-paired.csv#L160) | 12/42 [E1](../../paper/tables/e1-policy.csv#L13) |
| cargo | portwatch_balanced | 182/200 | 10.04 / 35.10 | 13015.03 / 50615.68 | 9.60 [7.36, 12.02] [Δ](../../paper/tables/e1-paired.csv#L170) | 3,412.28 [2,016.47, 5,019.63] [Δ](../../paper/tables/e1-paired.csv#L174) | 0/42 [E1](../../paper/tables/e1-policy.csv#L14) |
| cargo | portwatch_robust | 182/200 | 0.44 / 0.00 | 9602.75 / 44394.61 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L184) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L188) | 0/42 [E1](../../paper/tables/e1-policy.csv#L15) |
| cargo | R1 | 182/200 | 71.19 / 322.21 | 482.09 / 0.00 | 70.75 [51.07, 91.07] [Δ](../../paper/tables/e1-paired.csv#L198) | -9,120.66 [-12,046.80, -6,365.86] [Δ](../../paper/tables/e1-paired.csv#L202) | 41/42 [E1](../../paper/tables/e1-policy.csv#L16) |
| cargo | R2 | 111/200 | 116.03 / 376.05 | 0.00 / 0.00 | 116.00 [86.27, 146.69] [Δ](../../paper/tables/e1-paired.csv#L212) | -14,954.59 [-19,445.29, -10,731.88] [Δ](../../paper/tables/e1-paired.csv#L216) | 41/42 [E1](../../paper/tables/e1-policy.csv#L17) |
| cargo | R3 | 182/200 | 83.32 / 349.04 | 18783.14 / 0.00 | 82.88 [62.17, 104.63] [Δ](../../paper/tables/e1-paired.csv#L226) | 9,180.39 [-4,000.93, 24,776.77] [Δ](../../paper/tables/e1-paired.csv#L230) | 41/42 [E1](../../paper/tables/e1-policy.csv#L18) |
| cargo | R4 | 182/200 | 87.99 / 349.04 | 26656.79 / 0.00 | 87.55 [66.29, 109.52] [Δ](../../paper/tables/e1-paired.csv#L240) | 17,054.05 [1,159.84, 35,696.88] [Δ](../../paper/tables/e1-paired.csv#L244) | 42/42 [E1](../../paper/tables/e1-policy.csv#L19) |
| cargo | R5 | 182/200 | 71.19 / 322.21 | 482.09 / 0.00 | 70.75 [51.07, 91.07] [Δ](../../paper/tables/e1-paired.csv#L254) | -9,120.66 [-12,046.80, -6,365.86] [Δ](../../paper/tables/e1-paired.csv#L258) | 41/42 [E1](../../paper/tables/e1-policy.csv#L20) |
| cargo | time_only | 182/200 | 0.44 / 0.00 | 9602.75 / 44394.61 | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L268) | 0.00 [0.00, 0.00] [Δ](../../paper/tables/e1-paired.csv#L272) | 0/42 [E1](../../paper/tables/e1-policy.csv#L21) |

The [E1 summary](../../paper/tables/e1-policy.csv), [paired intervals](../../paper/tables/e1-paired.csv) and [signed-rank results](../../paper/tables/e1-signed-rank.csv) include the remaining metrics.

### Cargo rule ablation

The [ablation table](../../paper/tables/e1-ablation.csv) reports R1–R5, the robust incumbent and the time-only rule. Its [paired intervals](../../paper/tables/e1-ablation-paired.csv) use each rule's common scored cases with the incumbent. R2 can abstain, so inspect coverage before comparing means.

- time_only minus R1 · mean regret (h) -70.75 [-91.07, -51.07] on 182 cases. [CSV row](../../paper/tables/e1-mechanism-paired.csv#L2)
- time_only minus R1 · mean regret (USD) 9,120.66 [6,365.86, 12,046.80] on 182 cases. [CSV row](../../paper/tables/e1-mechanism-paired.csv#L6)
- R5 minus R1 · mean regret (h) 0.00 [0.00, 0.00] on 182 cases. [CSV row](../../paper/tables/e1-mechanism-paired.csv#L16)
- R5 minus R1 · mean regret (USD) 0.00 [0.00, 0.00] on 182 cases. [CSV row](../../paper/tables/e1-mechanism-paired.csv#L20)

R1, R2 with either fallback, and R5 chose identical options in **182/182 cargo cases**. The paper reports one cost-objective result for the group. R1 and R5 also matched on **190/190 vessel cases**. The time-only versus R1 contrast attributes the observed cargo cost gain to the cost objective. The hybrid gate added zero measured gain on either corpus.

### R2 on common cargo support

The conditional row uses cases where R2 chose an option. The fallback rows fill its abstentions with the recorded keep or incumbent choice. Deltas compare each row with the incumbent on the same cases.

| R2 scoring | Pairs | Fallbacks | Mean time regret (h) | Mean cost regret (USD) | Δ time (h) [95% CI] | Δ cost (USD) [95% CI] |
|---|---:|---:|---:|---:|---:|---:|
| R2 conditional | 111 | 0 | 116.03 | 0.00 | 116.00 [86.27, 146.69] | -14,954.59 [-19,445.29, -10,731.88] |
| R2 → keep | 182 | 71 | 71.19 | 482.09 | 70.75 [51.07, 91.07] | -9,120.66 [-12,046.80, -6,365.86] |
| R2 → incumbent | 182 | 71 | 71.19 | 482.09 | 70.75 [51.07, 91.07] | -9,120.66 [-12,046.80, -6,365.86] |

[R2 support table](../../paper/tables/e1-r2-support.csv)

### Common-support Pareto comparison

- Vessel · 190 cases scored by every plotted rule. [Pareto plot](../../paper/figures/e1-pareto-vessel.pdf) · [shared denominator](../../paper/tables/e1-pareto.csv#L2)
- Cargo, conditional R2 · 111 cases scored by every plotted rule. [Pareto plot](../../paper/figures/e1-pareto-cargo.pdf) · [shared denominator](../../paper/tables/e1-pareto.csv#L12)
- Cargo, R2 with either fallback · 182 cases scored by every plotted rule. [Pareto plot](../../paper/figures/e1-pareto-cargo-fallbacks.pdf) · [shared denominator](../../paper/tables/e1-pareto.csv#L22)

### Realised cost tails

Realised CVaR95 is the mean of the upper 5% of realised total costs across cases, with fractional weight at the cutoff. Predictive CVaR is the upper-tail mean of the simulated cost distribution for an individual option and case. R3 uses predictive CVaR to select the option. The regret columns subtract each case's realised cost oracle. Brackets are 95% case-bootstrap intervals. Maximum regret has a case ID and a point value. The cargo R1 group includes R2 under either fallback and R5. R2 conditional uses only the cases where it selected an option.

#### Synthetic cargo, all cases

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 182 | 20.88% [14.84%, 26.92%] | 44,395 [29,725, 52,470] | 89,251 (cargo-5139) | 346,464 [252,932, 422,922] |
| Time only | 182 | 20.88% [14.84%, 26.92%] | 44,395 [29,725, 52,470] | 89,251 (cargo-5139) | 346,464 [252,932, 422,922] |
| R1 group | 182 | 0.55% [0.00%, 1.65%] | 0 [0, 0] | 87,741 (cargo-5198) | 346,464 [252,704, 422,922] |
| R2 conditional | 111 | 0.00% [0.00%, 0.00%] | 0 [0, 0] | 0 (all 111 tied, IDs in CSV) | 128,526 [98,563, 168,053] |
| R3 | 182 | 4.40% [1.65%, 7.69%] | 0 [0, 0] | 759,546 (cargo-5136) | 572,489 [388,344, 730,451] |
| R4 | 182 | 5.49% [2.20%, 8.79%] | 0 [0, 874] | 759,546 (cargo-5136) | 620,786 [451,679, 745,111] |

#### Synthetic cargo, excluding cargo-5136

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 181 | 20.99% [14.92%, 27.07%] | 44,487 [29,869, 52,509] | 89,251 (cargo-5139) | 347,153 [253,709, 424,161] |
| Time only | 181 | 20.99% [14.92%, 27.07%] | 44,487 [29,869, 52,509] | 89,251 (cargo-5139) | 347,153 [253,709, 424,161] |
| R1 group | 181 | 0.55% [0.00%, 1.66%] | 0 [0, 0] | 87,741 (cargo-5198) | 347,153 [253,627, 424,161] |
| R2 conditional | 111 | 0.00% [0.00%, 0.00%] | 0 [0, 0] | 0 (all 111 tied, IDs in CSV) | 128,526 [98,563, 168,053] |
| R3 | 181 | 3.87% [1.10%, 6.63%] | 0 [0, 0] | 651,588 (cargo-5123) | 516,677 [356,760, 639,788] |
| R4 | 181 | 4.97% [2.21%, 8.29%] | 0 [0, 515] | 651,588 (cargo-5123) | 568,485 [418,997, 668,782] |

#### Synthetic vessel, illustrative $250/h conversion

| Rule | Cases | P(regret > $10k) | p90 regret ($) | Worst regret ($, case) | Realised CVaR95 ($) |
| --- | --- | --- | --- | --- | --- |
| Incumbent | 190 | 1.58% [0.00%, 3.68%] | 0 [0, 0] | 16,850 (vessel-5015) | 72,409 [59,875, 83,235] |
| R1 | 190 | 1.58% [0.00%, 3.68%] | 0 [0, 0] | 16,850 (vessel-5015) | 72,409 [59,875, 83,235] |
| R3 | 190 | 13.16% [8.42%, 17.89%] | 39,512 [1,132, 48,285] | 104,250 (vessel-5046) | 92,547 [85,205, 98,141] |
| R4 | 190 | 10.53% [6.32%, 14.74%] | 19,292 [0, 47,192] | 89,175 (vessel-5076) | 92,447 [80,338, 105,611] |

[All cases and comparator rules](../../paper/tables/e1-cost-tails.csv), [Exclude cargo-5136 and include all comparator rules](../../paper/tables/e1-cost-tails-without-outlier.csv).

### Worst-case replay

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

### Cargo VaR backtest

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

### Preregistered R5 decision

**Do not promote** under the committed gate.

- validation · vesselCoverage · 0.9 >= 0.9 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L2)
- validation · cargoCoverage · 0.94 >= 0.9 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L3)
- validation · vesselCapture · 0 >= 0.5 · fail. [CSV row](../../paper/tables/r5-promotion.csv#L4)
- validation · vesselP90Hours · 0 <= 1 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L5)
- validation · pairedCargoP90CostUsd · 0 <= 4.793e+04 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L6)
- test · vesselCoverage · 0.95 >= 0.9 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L7)
- test · cargoCoverage · 0.91 >= 0.9 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L8)
- test · vesselCapture · 0 >= 0.5 · fail. [CSV row](../../paper/tables/r5-promotion.csv#L9)
- test · vesselP90Hours · 0 <= 1 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L10)
- test · pairedCargoP90CostUsd · 0 <= 4.661e+04 · pass. [CSV row](../../paper/tables/r5-promotion.csv#L11)

## E2 · Variance reduction

[Log–log plot](../../paper/figures/e2-variance.pdf) · [SE and intervals](../../paper/tables/e2-variance.csv)

- Independent PRNG · 4096 futures per option. [CSV row](../../paper/tables/e2-stable-rank.csv#L2)
- CRN PRNG · 512 futures per option. [CSV row](../../paper/tables/e2-stable-rank.csv#L3)
- CRN scrambled Sobol · 512 futures per option. [CSV row](../../paper/tables/e2-stable-rank.csv#L4)

## E3 · Sensitivity

[Tornado](../../paper/figures/e3-tornado.pdf) · [endpoints](../../paper/tables/e3-tornado.csv) · [Sobol indices and intervals](../../paper/tables/e3-sobol.csv) · [index plot](../../paper/figures/e3-sobol.pdf)

## E4 · Cargo-blind comparison

- timeOnlyCostsMoreFraction · 0.2253, 95% CI [0.1648, 0.2912], 182 paired cases. [CSV row](../../paper/tables/e4-cargo-blind.csv#L2)
- meanExtraUsdAllPairs · 9121, 95% CI [6389, 1.204e+04], 182 paired cases. [CSV row](../../paper/tables/e4-cargo-blind.csv#L3)
- meanExtraUsdWhenMore · 4.049e+04, 95% CI [3.384e+04, 4.706e+04], 182 paired cases. [CSV row](../../paper/tables/e4-cargo-blind.csv#L4)

## E5 · Case studies

- s10-meridian · 10 kn has the lowest expected cost (similar median arrival versus keep · complete declared cost). [CSV row](../../paper/tables/e5-cases.csv#L3) [Arrival fan](../../paper/figures/e5-s10-meridian-arrival.pdf) · [Cost distribution](../../paper/figures/e5-s10-meridian-cost.pdf)
- suez-reefer · Keep via Suez has the lowest expected cost (similar median arrival versus keep · complete declared cost). [CSV row](../../paper/tables/e5-cases.csv#L4) [Arrival fan](../../paper/figures/e5-suez-reefer-arrival.pdf) · [Cost distribution](../../paper/figures/e5-suez-reefer-cost.pdf)
- suez-time-critical · Keep via Suez has the lowest expected cost (similar median arrival versus keep · complete declared cost). [CSV row](../../paper/tables/e5-cases.csv#L7) [Arrival fan](../../paper/figures/e5-suez-time-critical-arrival.pdf) · [Cost distribution](../../paper/figures/e5-suez-time-critical-cost.pdf)
- ever-given · Keep via Suez has the lowest expected cost (similar median arrival versus keep · complete declared cost). [CSV row](../../paper/tables/e5-cases.csv#L10) [Arrival fan](../../paper/figures/e5-ever-given-arrival.pdf) · [Cost distribution](../../paper/figures/e5-ever-given-cost.pdf)

The recorded Ever Given reopening is scored separately in the [conditional replay table](../../paper/tables/e5-historical-conditional.csv).

- s10-meridian · no flip from 0 to 48 h. [CSV row](../../paper/tables/e3-break-even.csv#L2)
- suez-reefer · 40.50–54.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L3)
- suez-reefer · 81.00–94.50 h. [CSV row](../../paper/tables/e3-break-even.csv#L4)
- suez-reefer · 121.50–135.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L5)
- suez-reefer · 175.50–189.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L6)
- suez-time-critical · 40.50–54.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L7)
- suez-time-critical · 229.50–243.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L8)
- ever-given · 54.00–67.50 h. [CSV row](../../paper/tables/e3-break-even.csv#L9)
- ever-given · 81.00–94.50 h. [CSV row](../../paper/tables/e3-break-even.csv#L10)
- ever-given · 94.50–108.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L11)
- ever-given · 148.50–162.00 h. [CSV row](../../paper/tables/e3-break-even.csv#L12)

[All rule choices](../../paper/tables/e5-rule-choices.csv) · [Excluded cost components](../../paper/tables/e5-unknown-costs.csv)

## Runtime

- matched clocks · 0.074 s · 3 options × 12 consignments · 1024 futures · converged at USD 0.00 SE. [CSV row](../../paper/tables/runtime.csv#L2)
- matched clocks · 0.068 s · 3 options × 12 consignments · 1024 futures · converged at USD 0.00 SE. [CSV row](../../paper/tables/runtime.csv#L3)
- matched clocks · 0.059 s · 3 options × 12 consignments · 1024 futures · converged at USD 0.00 SE. [CSV row](../../paper/tables/runtime.csv#L4)
- Suez stress · 0.368 s · 3 options × 12 consignments · 16384 futures · maximum N at USD 213.26 SE. [CSV row](../../paper/tables/runtime.csv#L5)
- Suez stress · 0.375 s · 3 options × 12 consignments · 16384 futures · maximum N at USD 267.16 SE. [CSV row](../../paper/tables/runtime.csv#L6)
- Suez stress · 0.381 s · 3 options × 12 consignments · 16384 futures · maximum N at USD 183.15 SE. [CSV row](../../paper/tables/runtime.csv#L7)
- Suez stress extended · 7.895 s · 3 options × 12 consignments · 1048576 futures · converged at USD 15.98 SE. [CSV row](../../paper/tables/runtime.csv#L8)
- Suez stress extended · 4.607 s · 3 options × 12 consignments · 524288 futures · converged at USD 20.55 SE. [CSV row](../../paper/tables/runtime.csv#L9)
- Suez stress extended · 4.428 s · 3 options × 12 consignments · 524288 futures · converged at USD 22.85 SE. [CSV row](../../paper/tables/runtime.csv#L10)

The extended stress calculation uses complete nested Sobol prefixes and leaves the interactive budget fixed. A row marked maximum N did not meet the USD 25 error target at the preregistered cap. [All convergence tiers](../../paper/tables/e5-suez-convergence.csv)

## Ex-ante audit of the ten vessel hindsight cases

Probabilities use the same frozen Monte Carlo futures that were available at the decision. The first column of probabilities lets the intervention vary by future. The next uses a fixed option.

| Case | Hindsight time gain (h) | P(any beats keep) | Largest P(fixed option beats keep) | P(modelled hindsight winner beats keep) | Best fixed expected time saving (h) |
|---|---:|---:|---:|---:|---:|
| vessel-5007 [row](../../paper/tables/e1-exante-vessel.csv#L2) | 7.80 | 20.5% | 20.1% | 20.1% | -14.29 |
| vessel-5015 [row](../../paper/tables/e1-exante-vessel.csv#L3) | 67.40 | 2.9% | 2.9% | 2.9% | -218.04 |
| vessel-5031 [row](../../paper/tables/e1-exante-vessel.csv#L4) | 4.50 | 14.6% | 14.6% | 14.6% | -18.01 |
| vessel-5047 [row](../../paper/tables/e1-exante-vessel.csv#L5) | 8.30 | 16.8% | 16.8% | 16.8% | -9.25 |
| vessel-5094 [row](../../paper/tables/e1-exante-vessel.csv#L6) | 2.10 | 9.4% | 9.4% | 9.4% | -7.24 |
| vessel-5114 [row](../../paper/tables/e1-exante-vessel.csv#L7) | 2.30 | 17.4% | 17.4% | 17.4% | -22.93 |
| vessel-5131 [row](../../paper/tables/e1-exante-vessel.csv#L8) | 0.30 | 13.3% | 13.3% | 13.3% | -13.59 |
| vessel-5133 [row](../../paper/tables/e1-exante-vessel.csv#L9) | 4.80 | 11.3% | 11.1% | 11.1% | -4.43 |
| vessel-5142 [row](../../paper/tables/e1-exante-vessel.csv#L10) | 56.60 | 6.2% | 6.2% | 6.2% | -171.65 |
| vessel-5152 [row](../../paper/tables/e1-exante-vessel.csv#L11) | 45.10 | 16.5% | 16.5% | 16.5% | -93.47 |

A fixed option had at least even odds in **0/10** cases and reached the frozen 90% threshold in **0/10**. A fixed option had positive modelled expected time savings in **0/10**. The frozen model supplied no majority-supported intervention for this subgroup. A zero estimate means no simulated wins in this run. [Per-case probabilities and numerical intervals](../../paper/tables/e1-exante-vessel.csv)

[Model expected versus realised regret by rule and objective](../../paper/tables/e1-expected-realised.csv) reports both realised oracle definitions, paired counts and 95% intervals for realised minus model regret.

## E6 · Robustness to hidden-truth misspecification

Positive USD gain favours R1 over the incumbent. The archived filename uses R5, which selects the same cargo options. The retained percentage divides each gain by the nominal gain on the same scored cases. Intervals use matched case resampling.

| Scenario | Cases | R1 cargo gain (USD) [95% CI] | Nominal gain (USD) | Gain retained [95% CI] |
|---|---:|---:|---:|---:|
| Nominal [row](../../paper/tables/e6-r5-gain.csv#L2) | 182 | 9,120.66 [6,385.67, 12,028.77] | 9,120.66 | 100.0% [100.0%, 100.0%] |
| Heavy tail [row](../../paper/tables/e6-r5-gain.csv#L3) | 182 | 9,411.92 [6,610.39, 12,401.53] | 9,120.66 | 103.2% [100.7%, 106.9%] |
| Shorter closure [row](../../paper/tables/e6-r5-gain.csv#L4) | 182 | 8,815.38 [6,159.47, 11,688.74] | 9,120.66 | 96.7% [94.7%, 98.1%] |
| Longer closure [row](../../paper/tables/e6-r5-gain.csv#L5) | 182 | 9,494.39 [6,673.33, 12,494.26] | 9,120.66 | 104.1% [102.6%, 106.0%] |
| Correlated delays [row](../../paper/tables/e6-r5-gain.csv#L6) | 182 | 9,123.37 [6,386.41, 12,037.12] | 9,120.66 | 100.0% [99.9%, 100.1%] |
| Fuel shock [row](../../paper/tables/e6-r5-gain.csv#L7) | 182 | 7,245.83 [4,878.78, 9,833.39] | 9,120.66 | 79.4% [74.3%, 83.3%] |
| Compound adverse [row](../../paper/tables/e6-r5-gain.csv#L8) | 182 | 8,000.06 [5,431.44, 10,742.71] | 9,120.66 | 87.7% [81.2%, 94.0%] |

The [E6 rule table](../../paper/tables/e6-policy.csv) reports mean and p90 regret for both objectives and corpora, plus paired intervals, captures and coverage. Fuel and congestion are outside the vessel scorecard. [Case scores](../../paper/data/e6-case-scores.csv)

## Port-approach forecast value (RQ3)

[Preregistered protocol](../DECISION_POLICY_GATE.md#port-approach-value-of-forecast-protocol)
(commit `d4005d795a5b480abb35044a487cd9bfa75930e8`). The single test run used seed
20261112 and scored 200 cases in 38 arrival-date
groups. Base and static conformal made identical choices in each rule.
The prespecified R1 primary criterion passed: replacing the fallback
with static conformal reduced mean cost regret by USD 985 (paired 95%
CI 174–1,913). This comparison changes the wait scale as well as supplying
information. The direct base-to-static comparison detects no decision
benefit from recalibration in this corpus. Wait is a synthetic outcome
linked to observed pressure, and the oracle has wait information only.

### Arm levels

Brackets are percentile intervals from the common arrival-date block
resamples. Regret is measured against the casewise hindsight minimum
for each objective. R1 and R3 optimise costs, so the wait oracle is
not a time-minimising policy.

| Rule | Comparison | Mean USD | p90 USD | Mean h | p90 h |
|---|---|---:|---:|---:|---:|
| R1 | No forecast | 1,038 [246, 1,945] | 0 [0, 0] | 16.09 [15.83, 16.35] | 18.28 [17.25, 19.11] |
| R1 | Base | 53 [0, 149] | 0 [0, 0] | 15.73 [15.42, 16.05] | 18.28 [17.25, 19.11] |
| R1 | Static conformal | 53 [0, 149] | 0 [0, 0] | 15.73 [15.42, 16.05] | 18.28 [17.25, 19.11] |
| R1 | Wait oracle | 0 [0, 0] | 0 [0, 0] | 15.78 [15.49, 16.07] | 18.28 [17.25, 19.11] |
| R3 | No forecast | 1,038 [246, 1,945] | 0 [0, 0] | 16.09 [15.83, 16.35] | 18.28 [17.25, 19.11] |
| R3 | Base | 269 [1, 723] | 0 [0, 0] | 15.80 [15.52, 16.10] | 18.28 [17.25, 19.11] |
| R3 | Static conformal | 269 [1, 723] | 0 [0, 0] | 15.80 [15.52, 16.10] | 18.28 [17.25, 19.11] |
| R3 | Wait oracle | 0 [0, 0] | 0 [0, 0] | 15.78 [15.49, 16.07] | 18.28 [17.25, 19.11] |

### Paired contrasts

Positive value favours the forecast; a positive gap favours the wait oracle. Base minus static isolates interval recalibration.

| Rule | Comparison | Mean USD | p90 USD | Mean h | p90 h |
|---|---|---:|---:|---:|---:|
| R1 | Fallback − base | 985 [174, 1,913] | 0 [0, 0] | 0.35 [0.14, 0.59] | 0.00 [0.00, 0.00] |
| R1 | Fallback − static | 985 [174, 1,913] | 0 [0, 0] | 0.35 [0.14, 0.59] | 0.00 [0.00, 0.00] |
| R1 | Base − oracle | 53 [0, 149] | 0 [0, 0] | -0.04 [-0.12, 0.02] | 0.00 [0.00, 0.00] |
| R1 | Static − oracle | 53 [0, 149] | 0 [0, 0] | -0.04 [-0.12, 0.02] | 0.00 [0.00, 0.00] |
| R1 | Base − static | 0 [0, 0] | 0 [0, 0] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| R3 | Fallback − base | 770 [102, 1,556] | 0 [0, 0] | 0.28 [0.11, 0.47] | 0.00 [0.00, 0.00] |
| R3 | Fallback − static | 770 [102, 1,556] | 0 [0, 0] | 0.28 [0.11, 0.47] | 0.00 [0.00, 0.00] |
| R3 | Base − oracle | 269 [1, 723] | 0 [0, 0] | 0.03 [-0.10, 0.21] | 0.00 [0.00, 0.00] |
| R3 | Static − oracle | 269 [1, 723] | 0 [0, 0] | 0.03 [-0.10, 0.21] | 0.00 [0.00, 0.00] |
| R3 | Base − static | 0 [0, 0] | 0 [0, 0] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

### Choices

| Rule | Arm | Keep | Slow | Speed up | Divert | Switched vs fallback | Switched vs base |
|---|---|---:|---:|---:|---:|---:|---:|
| R1 | fallback | 0 | 200 | 0 | 0 | 0 | 8 |
| R1 | base | 5 | 192 | 3 | 0 | 8 | 0 |
| R1 | static | 5 | 192 | 3 | 0 | 8 | 0 |
| R1 | oracle | 4 | 194 | 2 | 0 | 6 | 3 |
| R3 | fallback | 0 | 200 | 0 | 0 | 0 | 7 |
| R3 | base | 5 | 193 | 2 | 0 | 7 | 0 |
| R3 | static | 5 | 193 | 2 | 0 | 7 | 0 |
| R3 | oracle | 4 | 194 | 2 | 0 | 6 | 4 |

[Manifest](../../paper/RUN_MANIFEST.json) · [Exact levels](../../paper/tables/port-value-levels.csv) · [Exact contrasts](../../paper/tables/port-value-contrasts.csv) · [Case scores](../../paper/data/port-value-scores.csv) · [Option inputs and outcomes](../../paper/data/port-value-options.csv)
