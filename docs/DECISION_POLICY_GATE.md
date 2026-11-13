# Decision policy promotion gate

Measured 2026-09-15T10:02:24+00:00. Produced by `python scripts/benchmark_decisions.py`.

The robust recommendation policy (`portwatch_robust`) is a candidate; the BALANCED expected-value ranking (`portwatch_balanced`) is the incumbent. The candidate becomes the engine's default only if it clears every check below on the validation corpus and on the untouched test corpus. The conditions were fixed in `src/portwatch_os/decision/promotion.py` before either corpus was run:

- a material improvement is 10% on mean and p90 regret on VESSEL, the domain the policy changes; no rise anywhere else;
- the worst case may be at most 5% worse than the incumbent's;
- at least 100 cases per domain; seeds disjoint from the tuning corpus.

## Verdict: APPROVED

portwatch_robust approved on validation and test; it is the active policy.

Active policy: `portwatch_robust`.

## tuning corpus — REJECTED

| check | passed | evidence |
|---|---|---|
| no_more_violations | yes | VESSEL: 0 against 0; PORT: 16 against 16; CARGO: 31 against 31 |
| mean_regret_lower | yes | meanRegret: VESSEL: 0.16 against 5.72 (needs <= 5.15); PORT: 0.62 against 0.62 (must not rise); CARGO: 0.02 against 0.02 (must not rise) |
| p90_regret_lower | yes | p90Regret: VESSEL: 0.00 against 19.60 (needs <= 17.64); PORT: 1.60 against 1.60 (must not rise); CARGO: 0.00 against 0.00 (must not rise) |
| worst_case_not_worse | yes | VESSEL: worst 2.9 against 67.8 (+3.4 allowed); PORT: worst 7.0 against 7.0 (+0.4 allowed); CARGO: worst 0.5 against 0.5 (+0.0 allowed) |
| intervention_rate_reasonable | yes | VESSEL: intervenes 0% against 30%, unnecessary 0% against 75%, captures 0% of the 3 case(s) where an intervention was best (incumbent 100%); PORT: intervenes 80% against 80%, unnecessary 16% against 16%, captures 90% of the 29 case(s) where an intervention was best (incumbent 90%); CARGO: intervenes 25% against 25%, unnecessary 100% against 100%, captures 0% of the 0 case(s) where an intervention was best (incumbent 0%) |
| held_out | NO | seeds 1-40 against the tuning corpus's 1-40: overlapping; the result measures memorisation |
| sufficient_cases | NO | 40 declared cases in the smallest domain (100 required); refused by the engine: VESSEL 0, PORT 0, CARGO 0 (at most 10% allowed) |

## validation corpus — APPROVED

| check | passed | evidence |
|---|---|---|
| no_more_violations | yes | VESSEL: 0 against 0; PORT: 26 against 26; CARGO: 79 against 79 |
| mean_regret_lower | yes | meanRegret: VESSEL: 1.07 against 12.46 (needs <= 11.21); PORT: 1.30 against 1.30 (must not rise); CARGO: 0.01 against 0.01 (must not rise) |
| p90_regret_lower | yes | p90Regret: VESSEL: 0.00 against 36.90 (needs <= 33.21); PORT: 4.67 against 4.67 (must not rise); CARGO: 0.00 against 0.00 (must not rise) |
| worst_case_not_worse | yes | VESSEL: worst 80.1 against 80.1 (+4.0 allowed); PORT: worst 16.8 against 16.8 (+0.8 allowed); CARGO: worst 0.3 against 0.3 (+0.0 allowed) |
| intervention_rate_reasonable | yes | VESSEL: intervenes 0% against 44%, unnecessary 0% against 91%, captures 0% of the 5 case(s) where an intervention was best (incumbent 80%); PORT: intervenes 80% against 80%, unnecessary 30% against 30%, captures 85% of the 66 case(s) where an intervention was best (incumbent 85%); CARGO: intervenes 23% against 23%, unnecessary 100% against 100%, captures 0% of the 2 case(s) where an intervention was best (incumbent 0%) |
| held_out | yes | seeds 1001-1100 against the tuning corpus's 1-40: disjoint |
| sufficient_cases | yes | 100 declared cases in the smallest domain (100 required); refused by the engine: VESSEL 2, PORT 0, CARGO 0 (at most 10% allowed) |

## test corpus — APPROVED

| check | passed | evidence |
|---|---|---|
| no_more_violations | yes | VESSEL: 0 against 0; PORT: 45 against 45; CARGO: 158 against 158 |
| mean_regret_lower | yes | meanRegret: VESSEL: 1.05 against 12.14 (needs <= 10.93); PORT: 1.13 against 1.13 (must not rise); CARGO: 0.00 against 0.00 (must not rise) |
| p90_regret_lower | yes | p90Regret: VESSEL: 0.00 against 42.10 (needs <= 37.89); PORT: 3.88 against 3.88 (must not rise); CARGO: 0.00 against 0.00 (must not rise) |
| worst_case_not_worse | yes | VESSEL: worst 67.4 against 77.8 (+3.9 allowed); PORT: worst 16.9 against 16.9 (+0.8 allowed); CARGO: worst 0.2 against 0.2 (+0.0 allowed) |
| intervention_rate_reasonable | yes | VESSEL: intervenes 0% against 48%, unnecessary 0% against 93%, captures 0% of the 10 case(s) where an intervention was best (incumbent 70%); PORT: intervenes 79% against 79%, unnecessary 28% against 28%, captures 83% of the 135 case(s) where an intervention was best (incumbent 83%); CARGO: intervenes 32% against 32%, unnecessary 97% against 97%, captures 100% of the 2 case(s) where an intervention was best (incumbent 100%) |
| held_out | yes | seeds 5001-5200 against the tuning corpus's 1-40: disjoint |
| sufficient_cases | yes | 200 declared cases in the smallest domain (100 required); refused by the engine: VESSEL 0, PORT 0, CARGO 0 (at most 10% allowed) |

## What the gate does not decide

- It does not score WAIT against a second real observation: the benchmark has none, so a WAIT is scored by the stated model (the plan if the closure had ended by the re-evaluation instant, else the provisional option).
- It does not reward a hedge that loses on net. A policy that never intervenes on a corpus where no intervention pays is measured as correct on that corpus; the beneficial-intervention capture figure says how many paying interventions it declined, and the reader decides whether that is acceptable.
- The truth's backlog drain is drawn from a range the policy does not see; the policy's own drain is the mean of two recorded closures. The queue-model-agreement check inside the policy guards against a recommendation that rests on the drain assumption alone.
- PORT and CARGO are unchanged by the candidate; the gate checks them for regressions only.

## Cargo-aware R5 preregistration

Registration: [paper/PREREGISTRATION.json](../paper/PREREGISTRATION.json). The
registry stores the master seed, full tuning grid, code-input hashes, selected
thresholds and validation metrics. The only fitting command reads tuning
(seeds 1–40). It evaluates its fixed choice on validation (1001–1100).
The original vessel benchmark keeps its historical IDs. Synthetic cargo uses
distinct routing seeds offset by 100,000 and independently seeded cargo terms
and market/handling futures. The test IDs (5001–5200) were withheld from this
phase. Published historical incumbent aggregates were already known.

The candidate is a research-only comparison. Promotion requires **all** of the
following on both validation and test, evaluated with the locked thresholds:

- R5 has at least 90% scoreable case coverage in each corpus.
- R5 vessel p90 realised regret is at most 1 hour.
- R5 improves on keep in at least half of the vessel act-is-best cases,
  counted over all eligible cases. With ten such cases this requires five
  captures. An empty denominator cannot pass this gate.
- On paired scoreable cargo cases, R5 p90 cost regret is at most 105% of the
  active robust incumbent's p90 cost regret. If the incumbent is at zero,
  the candidate must also be at zero.

Coverage, abstentions, both test results and the verdict are published even
if validation has already rejected promotion. The rules and parameter grid
are fixed before the test run. The incumbent remains the operating default.

Locked registration hash: 47f4dcdc1b98cdce2d1ff25ed3d4a6baac49db6639c28c7cc442428c5c5f72dd

## Paper follow-up preregistration

This is a robustness and diagnostic follow-up to the published E1 test. It is
not an independent holdout or a second promotion gate. The original
preregistration, source hashes, train/validation/test split, policy code, seed
20261112, and R5 settings ($q=.90$, $\epsilon=.10$) remain fixed. No follow-up
test output is used to choose a policy, threshold, perturbation, or budget.
Smoke runs use only the tuning split.

### E6 truth perturbations

Each row is applied to hidden test outcomes only. The Monte Carlo, observed
event, feasibility, options and all R1–R5 choices use the original model and
the same random futures as E1. The incumbent's pre-existing contingent WAIT
can resolve differently only through its original rule for an observed
reopening by the review time.

| Scenario | Closure lognormal sigma | Positive-duration median | Closure–congestion latent rho | Fuel prices |
|---|---:|---:|---:|---:|
| Nominal | Original | Original | Original hidden-truth construction | Original |
| Heavy tail | 1.5× | 1× | Original | 1× |
| Shorter closure | 1× | 0.70× | Original | 1× |
| Longer closure | 1× | 1.30× | Original | 1× |
| Correlated delays | 1× | 1× | 0.50 | 1× |
| Fuel shock | 1× | 1× | Original | 1.50× |
| Compound adverse | 1.5× | 1.30× | 0.50 | 1.50× |

Use the same latent future for all options and scenarios in a case. To pair with
the published closure draws, sample the latent normal conditional on the
original rounded positive duration, using a uniform draw derived from
`SeedSequence([master, caseSeed, 1007])`. The draw integrates the rounding bin
and any mass at the 2 h floor. Retain the fizzle and nominal drain fraction.
The nominal row uses the exact original realised outcomes. For the correlation
scenarios use $Z_p=.50Z_c+.35Z_w+\sqrt{1-.50^2-.35^2}\,E_p$, then carry the
new port variate into the existing downstream-handling copula. $Z_c$ is the
conditional duration driver or an independent standard normal for fizzles.
The 0.50 is a latent correlation, not the Pearson correlation of zero-inflated
duration and berth hours. A fuel shock multiplies each realised cargo fuel
price by 1.50, with identical fuel draws and tonnes. The vessel scorecard has
no congestion or fuel exposure. Those scenarios reproduce its nominal scores.

Report realised time and USD regret against their separate, scenario-specific
oracles, coverage, and 10,000 paired case-bootstrap percentile intervals for
differences versus the incumbent. The cargo gain retained is the mean incumbent
minus R5 cost regret under a perturbation divided by the same nominal gain,
on common scored cases. Use the same resampled cases for numerator and
denominator. Report negative gain and undefined ratios explicitly. Report the
nominal denominator alongside each estimate.

### Follow-up diagnostics and numerical check

The cargo ablation reports R1–R5 and the incumbent, with the existing
time-only comparator to isolate the effect of the cargo objective. Report R5
minus R1 directly with paired intervals. Show both objectives throughout and
draw the Pareto frontier on cases all plotted rules score.

For the ten published vessel hindsight cases, report the ex-ante probability
that any sampled feasible intervention beats keep, the largest probability
for a single fixed intervention, and the probability for the hindsight winner
where the model includes it. Count cases with a fixed intervention at 50% and
at the frozen R5 threshold of 90%, and with positive modelled expected time
savings. Keep abstentions and unsupported options explicit. Compare model
expected and realised regret by rule on paired cases, distinguishing the
original realised oracle from the realised oracle restricted to modelled
options.

For the separate Suez stress fixture, extend the same eight scrambled Sobol
replicates and the three existing seeds through at most $2^{19}$ futures per
replicate, streaming batches capped at $2^{14}$. Continue to require the same
top-two order across consecutive powers of two and paired SE at most USD 25.
Report the first qualifying tier or the cap. This numerical extension applies
only to the stress fixture and has no effect on the holdout policy picks.

## E7 protocol · forecast calibration and synthetic decision sensitivity

Register this protocol before generating E7 test predictions or scoring E7
decisions. The earlier forecasting and decision holdouts are already public.
This follow-up is retrospective. It does not reopen the R5 promotion gate.

- Freeze the same PortWatch panel and the v1 lowest-MAE feature set: traffic
  history, static port descriptors, horizon and target-date calendar. Exclude
  all weather, trade, contextual and full-history regime features. Train the
  histogram GBM residual quantiles at .05, .10, .25, .50, .75, .90 and .95
  once, using only labels through 2026-07-05. Keep this fitted model fixed for
  calibration and test. Use origins from 2026-07-06 for calibration, retaining
  only targets before 2026-08-23. The final test uses origins from 2026-08-23
  with targets through 2026-10-02. The earlier v1 final-fold fit used a later
  cutoff and serves as a separate point-forecast benchmark.
- On the 0–100 scale, clip the base quantiles to the domain and expand wider
  bands as needed to contain the median and narrower bands. Within each
  horizon and nominal level (.50, .80, .90), fit a nonnegative symmetric
  conformal offset with the ceiling rank
  $\lceil(n+1)(1-\alpha)\rceil$ of $\max(l-y,y-u,0)$. Apply the offsets
  without using test outcomes. Clip and nest intervals again. Report counts,
  pre/post coverage and mean width by horizon and pooled. Serial dependence,
  overlapping horizons and source revisions preclude a distribution-free
  coverage guarantee for this chronological experiment.
- Overlay the same forecast row on all berth-exposed options in each frozen
  E1 cargo case and E5 fixture. Within each horizon, assign sorted case IDs
  without replacement to a seeded permutation of sorted test port–origin
  rows. Use the horizon obtained by rounding planned delivery hours up to
  days, clipped to the forecast range. The assignment ignores outcomes,
  and links by lead time only. The forecast dates and ports are unrelated
  to the synthetic journeys. The historical Ever Given fixture receives
  this overlay as a counterfactual illustration only.
- Feed the original or calibrated .10/.90 endpoints with the same .50
  median into the existing port sampler. Use its declared linear wait
  mapping with median 3 h, slope .36 h per index point and a floor of zero.
  Preserve the original exposure multipliers. This models wait sensitivity
  only, since neither the PortWatch target nor the corpus supplies verified
  berth-wait observations. S10 has zero berth exposure and is a control.
- Use identical scrambled Sobol futures across options and arms, at fixed
  original caps: four scrambles of 512 futures per E1 case, eight scrambles
  of 2,048 per E5 case. Hold rules, terms, closures and feasible options
  fixed. Score R1–R5 and time-only for E1. For R2, resolve abstentions to
  keep and report their counts in both arms. The primary decision contrast
  is R1. E1 uses each case's original hidden outcome and cost oracle. For
  E5 compare R1 with a fixed, independent sample of 4,096 reference futures
  from each original illustrative case, using its original assumed berth
  distribution. For Ever Given, condition the reference futures on the
  recorded reopening; cargo, vessel and other reference inputs remain
  illustrative.
- Report option switches with denominator and cost regret in both arms.
  Use 10,000 paired percentile bootstrap resamples for the switch fraction
  and calibrated-minus-original mean cost regret on E1 case pairs. For E5,
  report each fixture's deterministic option pair and a paired interval
  across reference futures for its cost-regret difference. The E5 fixtures
  are selected examples. Use seed 20261112 with distinct substreams for
  assignment, reference futures and resampling. Interpret all decision
  outcomes as synthetic sensitivities.

## Paper v3 follow-up protocol

Freeze the published E1 and E7 rows and their fitted models. Reuse the
master seed 20261112, feasible options, hidden outcomes, and E7 assignments.
The follow-up reuses examined test dates and synthetic outcomes. It does not
reopen the promotion gate or estimate operational benefits.

### Sampler tails

- Main E1 uses the fallback wait distribution with inverse-CDF knots
  (0.10, 0 h), (0.50, 3 h), and (0.90, 12 h). Main E7 uses the attached
  pressure quantiles at the same probabilities. Both hold the draw at the
  nearest outer knot below 0.10 or above 0.90. The wait map floors hours
  at zero and applies the original option exposure.
- For each of the 182 frozen E1 cargo cases, reproduce the original
  adaptive sample size and decisions for R1, R3 and R4. Reprice the same
  futures with linearly extrapolated inverse-CDF tails using the adjacent
  segment slopes, flooring wait at zero. Preserve the original realised
  cost oracle and all other variables. Also compare the original and
  statically calibrated E7 arms under pressure extrapolation, clipping
  pressure to [0, 100]. Keep the original E7 sample size in these arms.
- Report choice switches, paired mean regret change and its 10,000-draw
  percentile interval, and the observed maximum with case ID. Report
  p90 regret, realised cost CVaR95 and P(regret > USD 10,000), with paired
  case-bootstrap intervals. Report results separately for E1 and the E7
  pressure comparison.

### E7 margin and stress grid

- For each E7 case, reprice the original and statically calibrated arms
  with berth exposure set to zero, retaining their shared futures. For
  each option the expected wait cost is full expected cost minus that
  counterfactual, and its share divides by full expected cost. On the
  original arm, also remove closure to estimate its marginal expected
  cost under the same terms. Wait and closure effects can interact.
- Define the original R1 margin as runner-up minus winner mean cost.
  Divide the largest absolute change in expected wait cost across the
  case's options by the margin. Also report the largest change relative
  to the original winner's wait-cost change, divided by the same margin.
  Report median, p90, and maximum across positive-margin cases. Count
  ties and cases with fewer than two options separately.
- Start from the statically calibrated E7 arm with its original median.
  Cross half-width multipliers k in {1, 1.5, 2, 3, 5} with wait-slope
  multipliers m in {1, 2, 4}. Apply them around the median, clipping
  pressure to [0, 100]. Use the main endpoint-clamped inverse CDF and
  original exposure multipliers. All cells use the same per-case Sobol
  uniforms and original scoring outcomes.
- Compare each cell against (k=1, m=1) for R1 and R3. Report switches and
  the mean cost-regret difference with paired 95% percentile intervals
  from 10,000 resamples. Use common bootstrap draws across cells and
  rules. Report the first cell meeting 1% and 5% by increasing k*m,
  breaking ties by smaller m then smaller k. Also retain the full grid
  so the reader can compare different perturbations at a given threshold.
  Use distinct seeded substreams for the sampler and grid bootstraps.

### Rolling conformal calibration and interval score

- Reproduce the E7 history-plus-calendar quantile model fitted through
  2026-07-05. Verify the fixed predictions against the frozen E7 release.
  Reuse the original static corrections for August test origins. For each
  later calendar month compute new corrections by lead and nominal level
  from the preceding 48 calendar days of forecast origins, requiring the
  target date to precede the update. The data contain dates rather than
  verified availability timestamps. Use the same nonnegative conformal
  scores, finite-sample ceiling rank, physical clipping and interval
  nesting as E7. Freeze the correction for the entire month. Do not refit
  the GBM or tune the window using test outcomes.
- Report coverage, mean width, and mean interval score for base, static
  split conformal, and rolling conformal at 50%, 80%, and 90%, pooled and
  at every lead. The interval score is width plus 2/alpha times the
  distance from the interval when missed. Report raw interval performance
  by calibration and test block as a descriptive check for distribution
  shift. Overlapping targets and delayed publication limit inference.

## Port-approach value-of-forecast protocol

**Registration before outcomes.** On the branch from paper/v2 v3.4, use
master seed 20261112. Retain the existing tuning (1–40), validation
(1001–1100), and test (5001–5200) case seed ranges and the cargo offset
of 100,000 for cost and Sobol streams. No tuning is needed; the first
two ranges are reserved and will not be scored. Score the 200 test
cases once with this fixed specification. Abort for incomplete common
support, unknown costs, or abstention; no post-outcome exclusions.

**Cases and linkage.** There is no chokepoint or closure and no war-zone
exposure. The existing cargo_mix generator and cargo cost engine carry
over the consignment families, deadlines, shelf life, penalties and
other declared terms. Weather and downstream handling delays are zero;
berth wait is the only uncertain clock input. Use the existing
USD 450–650/t fuel range and the same cost declarations for every arm.
Each case uses a decision origin at noon UTC from 2026-08-23 through
2026-09-29 inclusive. Cycle through a permutation of the 38 origins
(stream [master, 810, firstSplitSeed]); assign one of eight directed
port pairs and the 58 or 62 h keep duration with independent per-case
draws from [master, cargoCaseSeed, 811]. The directed pairs, in order,
are Chennai–Kamarajar, Cochin–New Mangalore, JNPT–Mormugao,
Paradip–Vizag, then their reverses. The vessel archetype strata are
balanced within each split by a permutation from
[master, 812, firstSplitSeed]. Both carry illustrative consignments.
The four options are keep, slow (+8 h), speed up (−8 h) on the same
900 nm approach, or divert (+4 h sailing on a 920 nm approach and
+6 h onward to the original delivery area). Diversion assumes a
compatible berth, cargo handling, and onward connection at the paired
port, with USD 1,500 extra fixed cost. These are conditional synthetic
feasibility assumptions, not confirmed slots or route distances.
Fuel is 45 t at 900 nm in 60 h, scaled by hours/60 times (speed/15)^3.
Dwell/detention/unpowered bases are 14/18/2 h. The booked delivery clock
is the clean keep duration. Each option's nautical arrival date is the
UTC day of origin plus its sailing duration, before berth or onward
time. Use the frozen E7 row matching its port, origin, target and lead;
the linked target pressure comes from the dated frozen PortWatch
panel. All target dates stay within the held-out forecast block.

**Wait map.** The Ministry of Ports, Shipping and Waterways,
[Basic Port Statistics of India 2024–25](https://shipmin.gov.in/sites/default/files/BPS%202024-25_compressed.pdf),
Table 11 (printed p. 21, all major ports) and Table 2.1.16 (printed
p. 120, total container vessels), reports mean total pre-berthing
detention of 23.55 h and 8.35 h, respectively. Use these as the two
archetype anchors. For pressure p at port j, use
wait(p,j) = anchor × clip(p,0,100) / mean(training pressure at j),
with the denominator estimated only through 2026-07-05 using the frozen
panel. Thus each port's training mean wait equals its anchor. The shape
is linear, monotone, bounded by physical index limits, has zero
intercept, and has no additional residual variation, capacity feedback,
or seasonal rescaling. The published means anchor the level; neither
this shape nor the generated waits are measured vessel detention.

**Information arms.** (a) No forecast: unchanged engine fallback
p10/p50/p90 wait knots of 0/3/12 h. (b) Frozen base forecast p10/p50/p90
pressure mapped to wait for each option. (c) Frozen static-conformal
p10/p90 and the same p50 mapped the same way. (d) Wait oracle: use a
point mass at each option's mapped realised target pressure; no future
fuel price or cargo shocks are disclosed. All quantile arms use linear
interpolation and clamping outside the outer knots. Use the same 2,048
Sobol futures (four scrambles of 512; existing [master, cargoCaseSeed,
413] sampling seed) across options, arms and rules. Hidden ancillary
inputs are one independent shared draw per case from
[master, cargoCaseSeed, 1009]. The forecast-vs-fallback contrast tests
replacing the operational fallback with the mapped forecast, including
a scale change; static vs base isolates changing interval endpoints.

**Scoring and criterion.** Report R1 (minimum expected cost) and R3
(minimum predictive cost CVaR95) action counts, switch counts, and mean
and p90 realised USD and time regrets, each relative to its own
casewise hindsight minimum across feasible options. Report value as
(a) minus (b) and (a) minus (c); residual gaps as (b) minus (d) and (c)
minus (d); report (b) minus (c) separately to isolate recalibration.
These differences are between arm-specific means or arm-specific
empirical p90s (linear interpolation). Form paired 95% percentile
intervals using 10,000 common circular moving-block bootstrap draws
(stream [master, 813]): sort occupied planned keep-arrival dates, draw
blocks of three consecutive date groups with replacement, truncate to
the original number of date groups, and take all cases of sampled
groups. This keeps cases sharing arrival dates together and allows
nearby option dates to overlap. The primary criterion for forecast
usefulness is positive mean R1 USD regret reduction for (c) versus (a)
with the 95% CI wholly above zero. The other rule, base forecast,
recalibration contrast, p90 and time effects are secondary; report
them and any tradeoff without reclassifying the primary criterion.
