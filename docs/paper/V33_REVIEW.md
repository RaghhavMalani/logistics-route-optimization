# v3.3 review notes

## Verified cargo results

- Time-only and the incumbent chose the same option in all 182 cargo cases, so the cargo-blind contrast equals R1 versus the incumbent. The two rows share all realised cost-tail statistics. Their VaR columns have different availability because only time-only has predictive quantiles in this audit.
- R1 changed 41 choices. Relative to the incumbent, the time signs were 41 positive, zero negative and 141 ties. The cost signs were zero positive, 41 negative and 141 ties. Every changed choice was slower and cheaper. The Pratt paired Wilcoxon test yields p = 1.7 × 10⁻¹⁰ for both.
- R1 and the incumbent chose keep in all ten cases with positive weight in realised CVaR95, including the fractionally weighted cutoff case. Both therefore have realised CVaR95 of USD 346,464. The verification script prints all ten case IDs.

[Committed audit summary](../../paper/tables/v33-cargo-verification.csv), [reproducible audit](../../scripts/paper_v33_audit.py).

## Title options for author approval

The current title remains in the manuscript. Option 1 is my recommendation because it states the main research question, identifies the decision study and leaves room for the observed null.

1. **Do Better Port-Pressure Intervals Change Cargo-Aware Voyage Decisions? A Monte Carlo Study for Indian Ports**
2. **When Port-Pressure Recalibration Leaves Voyage Choices Unchanged: A Cargo-Aware Monte Carlo Study**
3. **Port-Pressure Calibration and Cargo-Aware Voyage Decisions: Time–Cost Trade-offs Under Chokepoint Disruptions**

## Item 9 · Port-only follow-up estimate

**Estimated effort: 3–5 working days**, including an independent check and a short report. Estimate 1–3 CPU-hours on the existing local setup and zero paid API spend for a retrospective synthetic study using retained forecast rows. An operational validation would need timestamped ship-level arrival and berth records, which are outside this estimate. This estimate does not register a protocol or authorize a run.

**Official wait scale.** The Ministry of Ports, Shipping and Waterways' *Basic Port Statistics of India 2024–25*, Table 11 (printed p. 21), reports an all-major-port mean pre-berthing detention of **23.55 h**, compared with **14.14 h** in 2023–24. It also gives port-specific annual means, for example **16.59 h** at Chennai, **8.85 h** at Cochin and **17.46 h** at Jawaharlal Nehru Port in 2024–25. Table 2.1.16 (printed p. 120) breaks out vessel types, including an **8.35 h** container-vessel mean across major ports. Table 2.1.24 separates port-account detention from total detention. Use port and vessel-type values where the cells are usable, and freeze any fallback hierarchy before scoring. The yearly means anchor the scale. They do not identify the shape of the wait distribution, the slope linking pressure to wait, or the empirical dispersion conditional on a forecast. [Ministry report](https://shipmin.gov.in/sites/default/files/BPS%202024-25_compressed.pdf)

**Design after approval.** Predeclare a zero-closure generator. Compare keeping the plan, changing arrival time, changing speed and taking a feasible alternative port. Require equivalent cargo handling and onward delivery accounting for the alternative port. Use each option's actual port and implied lead on a common forecast origin. Make wait the main stochastic cost term. Freeze independent hidden-outcome generation, train/validation choices, matching and scoring before test. Use about 40 development, 100 validation and 200 test cases with disjoint seeds and held-out origin-date blocks. Target adequate coverage across the available matched major ports. For a prespecified reference wait distribution and two declared sensitivity shapes, rerun the base versus static-conformal overlay with identical draws and outcomes. Report R1 and R3 switches and paired changes in realised mean cost regret, time regret and threshold exceedance. Bootstrap by origin-date blocks when cases share forecast rows or weather/port conditions.

**Risk of another null: medium to high.** Increasing the absolute wait scale can bring the cost gaps closer to the forecast effect. Symmetric width changes can still leave expected wait nearly unchanged, so R1 may remain stable. R3 may be more sensitive. Alternate-port transport and handling costs can dominate, and aggregate detention data do not identify day-specific wait or link it to pressure. Prespecify the scale, slope, shape and eligibility criteria, and report the full denominators. Results would describe synthetic propagation under these assumptions.

No port-only cases were generated or scored for this revision.

## Build and page counts

- Main IEEE PDF: six pages containing manuscript content, including page 6 where references begin. References occupy the end of page 6 plus one reference-only page, for seven total pages. The supplement is 11 pages.
- The optional main-paper Pareto layout was eight pages with content extending onto page 7, even with a reduced figure width. The figure stays on supplement page 11.
- Both PDFs compile with vector figures, zero overfull boxes and resolved references. The 29 bibliography entries match the audit. Tectonic reports startup font fallback messages.
- The numeric checker passes 303 manuscript claims and 2,224 supplement claims. Both ledgers retain exact committed values beside the rounded displays.

[Paper PDF](paper.pdf), [supplement PDF](supplement.pdf), [reference audit](REFS_CHECK.md), [change log](CHANGES.md).

## Abstract

Voyage planners need to know whether better uncertainty estimates change route and speed choices when delays carry cargo costs. Across 12 Indian ports, gradient boosting with traffic history and calendar features had the lowest benchmark mean absolute error (6.25 index points). Causal HMM regime features did not improve the GBM. At nominal 80% in the forecast-to-decision experiment, static conformal recalibration increased coverage from 72.1% to 75.1%. Monthly rolling calibration improved on the base forecast but scored worse than static calibration. On synthetic voyages with illustrative cargo contracts, expected-cost selection cut mean cost regret by USD 9,121 versus the time-based incumbent while increasing mean time regret by 70.75 h. Two risk-averse rules shared one USD 759,546 regret outlier driven by late-delivery penalties. In a synthetic Suez case, shared scrambled Sobol draws reduced the cost-gap standard error by a factor of 11.7 versus independent draws. Choices were insensitive to recalibration because changes in expected berth-wait cost were small relative to the decision margins. In the stress grid, the predictive CVaR rule first switched at least 1% of choices at triple interval width with the original wait slope. The expected-cost rule stayed fixed across the grid.
