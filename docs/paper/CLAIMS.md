# Numeric claims ledger

Each row supplies a displayed value in the manuscript. Repeated uses of the same claim use the same identifier.
CSV rows use unique equality selectors. JSON rows use dotted paths and zero-based array positions.
The formats round numeric values, convert fractions to percentages, or express USD in thousands.
Whitelisted mathematical constants are exempt only in equations. Protocol settings and case identifiers retain committed sources.
Run python docs/paper/check_claims.py from this checkout to verify the ledger and TeX values.

| Claim | Source | Row | Column | Format | Value |
|---|---|---|---|---|---|
| `one` | `paper/tables/manuscript-settings.csv` | `parameter=one` | `value` | `number:0` | `1` |
| `pressure-max` | `paper/tables/manuscript-settings.csv` | `parameter=pressureUpper` | `value` | `number:0` | `100` |
| `pressure-baseline` | `paper/tables/manuscript-settings.csv` | `parameter=pressureBaseline` | `value` | `number:0` | `50` |
| `traffic-window` | `paper/tables/manuscript-settings.csv` | `parameter=trafficWindow` | `value` | `number:0` | `7` |
| `baseline-days` | `paper/tables/manuscript-settings.csv` | `parameter=indexBaselineDays` | `value` | `number:0` | `14` |
| `lag-one` | `paper/tables/manuscript-settings.csv` | `parameter=lagShort` | `value` | `number:0` | `1` |
| `lag-three` | `paper/tables/manuscript-settings.csv` | `parameter=lagMedium` | `value` | `number:0` | `3` |
| `v1-weather-lag` | `paper/tables/manuscript-settings.csv` | `parameter=v1WeatherLag` | `value` | `number:0` | `7` |
| `weather-lookahead` | `paper/tables/manuscript-settings.csv` | `parameter=archivedForwardDays` | `value` | `number:0` | `5` |
| `level50` | `paper/tables/manuscript-settings.csv` | `parameter=nominal50` | `value` | `number:0` | `50` |
| `level80` | `paper/tables/manuscript-settings.csv` | `parameter=nominal80` | `value` | `number:0` | `80` |
| `level90` | `paper/tables/manuscript-settings.csv` | `parameter=nominal90` | `value` | `number:0` | `90` |
| `alpha-cvar` | `paper/tables/manuscript-settings.csv` | `parameter=alphaCvar` | `value` | `number:2` | `0.95` |
| `ci-level` | `paper/tables/manuscript-settings.csv` | `parameter=confidenceLevel` | `value` | `number:0` | `95` |
| `priority` | `paper/tables/manuscript-settings.csv` | `parameter=priority` | `value` | `number:0` | `1` |
| `time-price` | `paper/tables/manuscript-settings.csv` | `parameter=timePrice` | `value` | `number:0` | `250` |
| `cif-factor` | `paper/tables/manuscript-settings.csv` | `parameter=insuredCifFactor` | `value` | `number:2` | `1.10` |
| `tail-threshold` | `paper/tables/manuscript-settings.csv` | `parameter=tailThreshold` | `value` | `number:0` | `10,000` |
| `mc-threshold` | `paper/tables/manuscript-settings.csv` | `parameter=mcThreshold` | `value` | `number:0` | `25` |
| `e1-scrambles` | `paper/tables/manuscript-settings.csv` | `parameter=e1Scrambles` | `value` | `number:0` | `4` |
| `e1-draws` | `paper/tables/manuscript-settings.csv` | `parameter=e1PerScramble` | `value` | `number:0` | `512` |
| `e5-scrambles` | `paper/tables/manuscript-settings.csv` | `parameter=e5Scrambles` | `value` | `number:0` | `8` |
| `e5-draws` | `paper/tables/manuscript-settings.csv` | `parameter=e5PerScramble` | `value` | `number:0` | `2,048` |
| `wait-median` | `paper/tables/manuscript-settings.csv` | `parameter=waitMedian` | `value` | `number:0` | `3` |
| `wait-slope` | `paper/tables/manuscript-settings.csv` | `parameter=waitSlope` | `value` | `number:2` | `0.36` |
| `ports` | `paper/data/e7-forecast-metadata.json` |  | `ports` | `number:0` | `12` |
| `panel-rows` | `paper/data/e7-forecast-metadata.json` |  | `panelRows` | `number:0` | `4,740` |
| `panel-start` | `paper/data/e7-forecast-metadata.json` |  | `panelStart` | `literal` | `2025-09-03` |
| `panel-end` | `paper/data/e7-forecast-metadata.json` |  | `panelEnd` | `literal` | `2026-10-02` |
| `e7-train-end` | `paper/data/e7-forecast-metadata.json` |  | `trainTargetThrough` | `literal` | `2026-07-05` |
| `e7-cal-start` | `paper/data/e7-forecast-metadata.json` |  | `calibrationOriginFrom` | `literal` | `2026-07-06` |
| `e7-cal-end` | `paper/data/e7-forecast-metadata.json` |  | `calibrationTargetThrough` | `literal` | `2026-08-22` |
| `e7-test-start` | `paper/data/e7-forecast-metadata.json` |  | `testOriginFrom` | `literal` | `2026-08-23` |
| `e7-test-end` | `paper/data/e7-forecast-metadata.json` |  | `testOriginThrough` | `literal` | `2026-10-01` |
| `horizons` | `paper/data/e7-forecast-metadata.json` |  | `horizonDays` | `number:0` | `10` |
| `test-rows` | `paper/data/e7-forecast-metadata.json` |  | `testRows` | `number:0` | `4,260` |
| `folds` | `paper/data/forecast-v1-summary.json` | `summary` | `folds` | `number:0` | `5` |
| `gbm-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `mae` | `number:4` | `6.2494` |
| `gbm-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `rmse` | `number:4` | `8.4800` |
| `gbm-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `coverage_80pct` | `percent:2` | `70.07` |
| `gbm-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `interval_width` | `number:2` | `17.00` |
| `wx-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `mae` | `number:4` | `6.2842` |
| `wx-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `rmse` | `number:4` | `8.5366` |
| `wx-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `coverage_80pct` | `percent:2` | `73.19` |
| `wx-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `interval_width` | `number:2` | `17.38` |
| `ens-mae` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `mae` | `number:4` | `6.3628` |
| `ens-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `rmse` | `number:4` | `8.6956` |
| `ens-cov` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `coverage_80pct` | `percent:2` | `87.28` |
| `ens-width` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `interval_width` | `number:2` | `23.37` |
| `hist-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `mae` | `number:4` | `6.3968` |
| `hist-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `rmse` | `number:4` | `8.6308` |
| `hist-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `coverage_80pct` | `percent:2` | `84.04` |
| `hist-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `interval_width` | `number:2` | `21.54` |
| `ridge-mae` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `mae` | `number:4` | `6.4893` |
| `ridge-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `rmse` | `number:4` | `8.4623` |
| `ridge-cov` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `coverage_80pct` | `percent:2` | `85.85` |
| `ridge-width` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `interval_width` | `number:2` | `23.36` |
| `pers-mae` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `mae` | `number:4` | `6.6735` |
| `pers-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `rmse` | `number:4` | `9.0992` |
| `pers-cov` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `coverage_80pct` | `percent:2` | `88.40` |
| `pers-width` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `interval_width` | `number:2` | `26.13` |
| `lag-mae` | `paper/tables/forecast-v1-models.csv` | `model=Seasonal naive (7d)` | `mae` | `number:4` | `8.4191` |
| `lag-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Seasonal naive (7d)` | `rmse` | `number:4` | `11.2921` |
| `r5-q` | `paper/RUN_MANIFEST.json` | `selected` | `q` | `number:2` | `0.90` |
| `r5-epsilon` | `paper/RUN_MANIFEST.json` | `selected` | `epsilon` | `number:2` | `0.10` |
| `seed` | `paper/RUN_MANIFEST.json` |  | `seed` | `literal` | `20261112` |
| `cpu-threads` | `paper/RUN_MANIFEST.json` |  | `logicalCpus` | `number:0` | `24` |
| `bootstrap-count` | `paper/RUN_MANIFEST.json` |  | `bootstrapResamples` | `number:0` | `10,000` |
| `e1e6-seconds` | `paper/RUN_MANIFEST.json` | `runtimeSeconds` | `total` | `number:2` | `209.87` |
| `e7-seconds` | `paper/RUN_MANIFEST.json` | `e7.runtimeSeconds` | `total` | `number:2` | `61.60` |
| `cargo-offered` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `offered` | `number:0` | `200` |
| `vessel-offered` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R1` | `offered` | `number:0` | `200` |
| `cargo-pairs` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `scored` | `number:0` | `182` |
| `vessel-pairs` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R1` | `scored` | `number:0` | `190` |
| `cargo-captured` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `captured` | `number:0` | `41` |
| `cargo-capturable` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `actIsBest` | `number:0` | `42` |
| `incumbent-cost` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=portwatch_robust` | `costUsdMean` | `number:2` | `9,602.75` |
| `r1-cost` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `costUsdMean` | `number:2` | `482.09` |
| `vessel-captured` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `captured` | `number:0` | `0` |
| `vessel-capturable` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `eligible` | `number:0` | `10` |
| `r5-capture-gate` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `threshold` | `percent:0` | `50` |
| `r2-native-pairs` | `paper/tables/e1-r2-support.csv` | `policy=R2` | `pairedCases` | `number:0` | `111` |
| `e4-extra-share` | `paper/tables/e4-cargo-blind.csv` | `metric=timeOnlyCostsMoreFraction` | `estimate` | `percent:2` | `22.53` |
| `cargo-gain` | `paper/tables/e1-mechanism-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean;reference=R1` | `differenceVsReference` | `number:2` | `9,120.66` |
| `abl-time-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `0.00` |
| `abl-time-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `lower95` | `number:2` | `0.00` |
| `abl-time-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `upper95` | `number:2` | `0.00` |
| `abl-time-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `0.00` |
| `abl-time-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `lower95` | `thousands:2` | `0.00` |
| `abl-time-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `upper95` | `thousands:2` | `0.00` |
| `cargo-r1-hours-delta` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `70.75` |
| `abl-r1-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `lower95` | `number:2` | `51.07` |
| `abl-r1-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `upper95` | `number:2` | `91.07` |
| `abl-r1-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `-9.12` |
| `abl-r1-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `lower95` | `thousands:2` | `-12.05` |
| `abl-r1-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `upper95` | `thousands:2` | `-6.37` |
| `abl-r2-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `116.00` |
| `abl-r2-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `lower95` | `number:2` | `86.27` |
| `abl-r2-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `upper95` | `number:2` | `146.69` |
| `abl-r2-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `-14.95` |
| `abl-r2-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `lower95` | `thousands:2` | `-19.45` |
| `abl-r2-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `upper95` | `thousands:2` | `-10.73` |
| `abl-r3-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `82.88` |
| `abl-r3-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `lower95` | `number:2` | `62.17` |
| `abl-r3-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `upper95` | `number:2` | `104.63` |
| `abl-r3-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `9.18` |
| `abl-r3-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `lower95` | `thousands:2` | `-4.00` |
| `abl-r3-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `upper95` | `thousands:2` | `24.78` |
| `abl-r4-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `87.55` |
| `abl-r4-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `lower95` | `number:2` | `66.29` |
| `abl-r4-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `upper95` | `number:2` | `109.52` |
| `abl-r4-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `17.05` |
| `abl-r4-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `lower95` | `thousands:2` | `1.16` |
| `abl-r4-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `upper95` | `thousands:2` | `35.70` |
| `e2-independent` | `paper/tables/e2-stable-rank.csv` | `method=Independent PRNG` | `futuresPerOptionToStableRank` | `number:0` | `4,096` |
| `e2-shared` | `paper/tables/e2-stable-rank.csv` | `method=CRN scrambled Sobol` | `futuresPerOptionToStableRank` | `number:0` | `512` |
| `se-ratio` | `paper/tables/manuscript-derived.csv` | `metric=seRatio` | `value` | `number:1` | `11.7` |
| `se-ratio-futures` | `paper/tables/manuscript-derived.csv` | `metric=seRatioFutures` | `value` | `number:0` | `65,536` |
| `suez-s-min` | `paper/tables/manuscript-derived.csv` | `metric=suezSecondsMin` | `value` | `number:1` | `4.4` |
| `suez-s-max` | `paper/tables/manuscript-derived.csv` | `metric=suezSecondsMax` | `value` | `number:1` | `7.9` |
| `suez-n-min` | `paper/tables/manuscript-derived.csv` | `metric=suezFuturesMin` | `value` | `number:0` | `524,288` |
| `suez-n-max` | `paper/tables/manuscript-derived.csv` | `metric=suezFuturesMax` | `value` | `number:0` | `1,048,576` |
| `e7-fixture-count` | `paper/tables/manuscript-derived.csv` | `metric=e7CaseCount` | `value` | `number:0` | `4` |
| `e7-fixture-switches` | `paper/tables/manuscript-derived.csv` | `metric=e7CaseSwitches` | `value` | `number:0` | `0` |
| `suez-flip-low` | `paper/tables/e3-break-even.csv` | `case=suez-time-critical;fromOptionId=keep;toOptionId=cape` | `lowerHours` | `number:1` | `229.5` |
| `suez-flip-high` | `paper/tables/e3-break-even.csv` | `case=suez-time-critical;fromOptionId=keep;toOptionId=cape` | `upperHours` | `number:1` | `243.0` |
| `e6-retain-min` | `paper/tables/e6-r5-gain.csv` | `scenario=Fuel shock` | `retainedFraction` | `percent:1` | `79.4` |
| `e6-retain-max` | `paper/tables/e6-r5-gain.csv` | `scenario=Longer closure` | `retainedFraction` | `percent:1` | `104.1` |
| `e7-mae` | `paper/tables/e7-coverage.csv` | `horizon=all;nominalPercent=80` | `medianMae` | `number:4` | `6.3985` |
| `e5-reference-futures` | `paper/tables/e7-case-studies.csv` | `case=s10-meridian` | `referenceFutures` | `number:0` | `4,096` |
| `e7-r1-switches` | `paper/tables/e7-cargo-decisions.csv` | `rule=R1` | `switches` | `number:0` | `0` |
| `e7-cargo-pairs` | `paper/tables/e7-cargo-decisions.csv` | `rule=R1` | `pairs` | `number:0` | `182` |
| `tbl-cargo-portwatch-robust-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `20.88` |
| `tbl-cargo-portwatch-robust-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretP90Usd` | `estimate` | `number:0` | `44,395` |
| `tbl-cargo-portwatch-robust-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,251` |
| `tbl-cargo-portwatch-robust-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5139` |
| `tbl-cargo-portwatch-robust-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` |
| `tbl-cargo-time-only-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `20.88` |
| `tbl-cargo-time-only-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretP90Usd` | `estimate` | `number:0` | `44,395` |
| `tbl-cargo-time-only-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,251` |
| `tbl-cargo-time-only-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5139` |
| `tbl-cargo-time-only-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` |
| `tbl-cargo-time-only-var` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `exceedanceRate` | `percent:2` | `4.95` |
| `tbl-cargo-time-only-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` |
| `tbl-cargo-r1-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `0.55` |
| `tbl-cargo-r1-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-cargo-r1-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretWorstUsd` | `estimate` | `number:0` | `87,741` |
| `tbl-cargo-r1-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5198` |
| `tbl-cargo-r1-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` |
| `tbl-cargo-r1-var` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `exceedanceRate` | `percent:2` | `4.95` |
| `tbl-cargo-r1-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` |
| `tbl-cargo-r2-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `0.00` |
| `tbl-cargo-r2-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-cargo-r2-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=costRegretWorstUsd` | `estimate` | `number:0` | `0` |
| `tbl-cargo-r2-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `128,526` |
| `tbl-cargo-r2-var` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `exceedanceRate` | `percent:2` | `3.60` |
| `tbl-cargo-r2-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `kupiecPValue` | `number:3` | `0.478` |
| `tbl-cargo-r3-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `4.40` |
| `tbl-cargo-r3-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-cargo-r3-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretWorstUsd` | `estimate` | `number:0` | `759,546` |
| `tbl-cargo-r3-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5136` |
| `tbl-cargo-r3-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `572,489` |
| `tbl-cargo-r3-var` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `exceedanceRate` | `percent:2` | `4.95` |
| `tbl-cargo-r3-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` |
| `tbl-cargo-r4-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `5.49` |
| `tbl-cargo-r4-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-cargo-r4-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretWorstUsd` | `estimate` | `number:0` | `759,546` |
| `tbl-cargo-r4-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5136` |
| `tbl-cargo-r4-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `620,786` |
| `tbl-cargo-r4-var` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `exceedanceRate` | `percent:2` | `4.40` |
| `tbl-cargo-r4-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `kupiecPValue` | `number:3` | `0.703` |
| `tbl-vessel-portwatch-robust-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `1.58` |
| `tbl-vessel-portwatch-robust-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-vessel-portwatch-robust-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretWorstUsd` | `estimate` | `number:0` | `16,850` |
| `tbl-vessel-portwatch-robust-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5015` |
| `tbl-vessel-portwatch-robust-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `72,409` |
| `tbl-vessel-r1-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `1.58` |
| `tbl-vessel-r1-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` |
| `tbl-vessel-r1-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretWorstUsd` | `estimate` | `number:0` | `16,850` |
| `tbl-vessel-r1-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5015` |
| `tbl-vessel-r1-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `72,409` |
| `tbl-vessel-r3-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `13.16` |
| `tbl-vessel-r3-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretP90Usd` | `estimate` | `number:0` | `39,512` |
| `tbl-vessel-r3-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretWorstUsd` | `estimate` | `number:0` | `104,250` |
| `tbl-vessel-r3-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5046` |
| `tbl-vessel-r3-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `92,547` |
| `tbl-vessel-r4-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=probabilityCostRegretOver10000` | `estimate` | `percent:2` | `10.53` |
| `tbl-vessel-r4-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretP90Usd` | `estimate` | `number:0` | `19,292` |
| `tbl-vessel-r4-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,175` |
| `tbl-vessel-r4-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5076` |
| `tbl-vessel-r4-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `92,447` |
| `var-confidence` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `confidence` | `percent:0` | `95` |
| `worst-probability` | `paper/tables/e1-worst-cargo-cases.csv` | `case=cargo-5136` | `modelRegretGeObservedProbability` | `percent:2` | `29.86` |
| `worst-share-r3` | `paper/tables/e1-worst-cargo-cvar-influence.csv` | `rule=R3;case=cargo-5136` | `fractionOfCvar` | `percent:2` | `17.27` |
| `worst-share-r4` | `paper/tables/e1-worst-cargo-cvar-influence.csv` | `rule=R4;case=cargo-5136` | `fractionOfCvar` | `percent:2` | `15.93` |
| `knot-low` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailLowerProbability` | `value` | `percent:0` | `10` |
| `knot-mid` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailMedianProbability` | `value` | `percent:0` | `50` |
| `knot-high` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailUpperProbability` | `value` | `percent:0` | `90` |
| `knot-h-low` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackLowerHours` | `value` | `number:0` | `0` |
| `knot-h-mid` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackMedianHours` | `value` | `number:0` | `3` |
| `knot-h-high` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackUpperHours` | `value` | `number:0` | `12` |
| `sampler-r3-switches` | `paper/tables/v3-sampler-comparisons.csv` | `comparison=E1 fallback tails;rule=R3` | `switches` | `number:0` | `1` |
| `margin-median` | `paper/tables/v3-margin-summary.csv` | `metric=marginUsdMedian` | `value` | `number:0` | `21,371` |
| `margin-ratio-med` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioMedian` | `value` | `percent:3` | `0.037` |
| `margin-ratio-p90` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioP90` | `value` | `percent:3` | `0.647` |
| `margin-ratio-max` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioMax` | `value` | `percent:2` | `23.34` |
| `margin-positive` | `paper/tables/v3-margin-summary.csv` | `metric=positiveMargins` | `value` | `number:0` | `181` |
| `margin-wait` | `paper/tables/v3-margin-summary.csv` | `metric=originalWaitShareMedian` | `value` | `percent:2` | `0.30` |
| `margin-cargo` | `paper/tables/v3-margin-summary.csv` | `metric=originalCargoShareMedian` | `value` | `percent:2` | `67.80` |
| `grid-first-k` | `paper/tables/v3-stress-thresholds.csv` | `rule=R3;threshold=0.01` | `k` | `number:0` | `3` |
| `grid-first-m` | `paper/tables/v3-stress-thresholds.csv` | `rule=R3;threshold=0.01` | `m` | `number:0` | `1` |
| `grid-first-count` | `paper/tables/v3-stress-thresholds.csv` | `rule=R3;threshold=0.01` | `switches` | `number:0` | `2` |
| `grid-one` | `paper/tables/v3-protocol-settings.csv` | `parameter=stressOnePct` | `value` | `percent:0` | `1` |
| `grid-five` | `paper/tables/v3-protocol-settings.csv` | `parameter=stressFivePct` | `value` | `percent:0` | `5` |
| `rolling-days` | `paper/tables/v3-protocol-settings.csv` | `parameter=rollingLookbackDays` | `value` | `number:0` | `48` |
| `shift-cov-50` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=50` | `coverage` | `percent:2` | `50.10` |
| `shift-cov-80` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=80` | `coverage` | `percent:2` | `78.63` |
| `shift-cov-90` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=90` | `coverage` | `percent:2` | `87.51` |
| `cal-base-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `coverage` | `percent:2` | `37.79` |
| `cal-base-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.58` |
| `cal-base-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.74` |
| `cal-static-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `coverage` | `percent:2` | `38.87` |
| `cal-static-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.96` |
| `cal-static-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.64` |
| `cal-rolling-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `coverage` | `percent:2` | `38.57` |
| `cal-rolling-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.84` |
| `cal-rolling-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.67` |
| `cal-base-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `coverage` | `percent:2` | `72.14` |
| `cal-base-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `18.03` |
| `cal-base-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.53` |
| `cal-static-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `coverage` | `percent:2` | `75.12` |
| `cal-static-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `19.32` |
| `cal-static-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.05` |
| `cal-rolling-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `coverage` | `percent:2` | `73.80` |
| `cal-rolling-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `18.76` |
| `cal-rolling-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.27` |
| `cal-base-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `coverage` | `percent:2` | `84.60` |
| `cal-base-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `23.88` |
| `cal-base-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `38.12` |
| `cal-static-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `coverage` | `percent:2` | `89.37` |
| `cal-static-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `26.82` |
| `cal-static-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `37.23` |
| `cal-rolling-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `coverage` | `percent:2` | `86.88` |
| `cal-rolling-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `25.18` |
| `cal-rolling-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `37.92` |
| `cargo-agreement` | `paper/RUN_MANIFEST.json` | `cargoChoiceAgreement` | `matchingChoices` | `number:0` | `182` |
| `vessel-inc-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=portwatch_robust` | `hoursMean` | `number:2` | `1.05` |
| `vessel-r3-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R3` | `hoursMean` | `number:2` | `30.28` |
| `vessel-r4-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R4` | `hoursMean` | `number:2` | `22.17` |
| `wilcoxon-time` | `paper/tables/e1-signed-rank.csv` | `domain=cargo;policy=R1;regret=hours` | `pTwoSided` | `scientific:2` | `1.70e-10` |
| `wilcoxon-cost` | `paper/tables/e1-signed-rank.csv` | `domain=cargo;policy=R1;regret=costUsd` | `pTwoSided` | `scientific:2` | `1.70e-10` |
| `e4-extra-mean` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `estimate` | `number:0` | `40,487` |
| `e4-extra-lo` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `lower95` | `number:0` | `33,841` |
| `e4-extra-hi` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `upper95` | `number:0` | `47,057` |
| `abstract-se-ratio` | `paper/tables/manuscript-derived.csv` | `metric=seRatio` | `value` | `number:1` | `11.7` |
| `wait-mechanism-options` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `options` | `number:0` | `612` |
| `wait-mechanism-mean` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `meanWaitDeltaMedianAbsUsd` | `number:0` | `167` |
| `wait-mechanism-tail` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `tailWaitDeltaMedianAbsUsd` | `number:0` | `729` |
| `wait-mechanism-total` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `totalCvarWaitDeltaMedianAbsUsd` | `number:0` | `270` |
| `wait-mechanism-raw-hours` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `rawWaitDeltaMeanHours` | `number:2` | `-0.30` |
| `wait-mechanism-floor-hours` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `floorCorrectionDeltaMeanHours` | `number:2` | `1.99` |
| `var-count-r1-90` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.9` | `exceedances` | `number:0` | `15` |
| `var-count-r1-95` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `exceedances` | `number:0` | `9` |
| `var-count-r2-90` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.9` | `exceedances` | `number:0` | `7` |
| `var-count-r2-95` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `exceedances` | `number:0` | `4` |
| `var-count-r3-90` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.9` | `exceedances` | `number:0` | `16` |
| `var-count-r3-95` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `exceedances` | `number:0` | `9` |
| `var-count-r4-90` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.9` | `exceedances` | `number:0` | `15` |
| `var-count-r4-95` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `exceedances` | `number:0` | `8` |
| `var-count-time-only-90` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.9` | `exceedances` | `number:0` | `17` |
| `var-count-time-only-95` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `exceedances` | `number:0` | `9` |
| `var-count-r2-90-expected` | `paper/tables/v31-var-expected.csv` | `rule=R2;confidence=0.9` | `expectedCount` | `number:0` | `11` |
| `var-count-r2-95-expected` | `paper/tables/v31-var-expected.csv` | `rule=R2;confidence=0.95` | `expectedCount` | `number:0` | `6` |
| `var-count-r3-90-expected` | `paper/tables/v31-var-expected.csv` | `rule=R3;confidence=0.9` | `expectedCount` | `number:0` | `18` |
| `var-count-r3-95-expected` | `paper/tables/v31-var-expected.csv` | `rule=R3;confidence=0.95` | `expectedCount` | `number:0` | `9` |
| `twin-q-test` | `data/research_release/capabilities/constrained_rl_report.json` | `test.3` | `meanReward` | `number:2` | `-211.99` |
| `twin-lookahead-test` | `data/research_release/capabilities/constrained_rl_report.json` | `test.2` | `meanReward` | `number:2` | `-179.31` |
| `twin-test-n` | `data/research_release/capabilities/constrained_rl_report.json` | `test.3` | `episodes` | `number:0` | `100` |
| `reg-mae-base` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `baseline` | `number:4` | `6.3985` |
| `reg-mae` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `regime` | `number:4` | `6.4271` |
| `reg-mae-delta` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `delta` | `number:3` | `0.029` |
| `reg-mae-lo` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `lower95` | `number:3` | `-0.034` |
| `reg-mae-hi` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `upper95` | `number:3` | `0.119` |
| `reg-is-delta` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `delta` | `number:3` | `0.630` |
| `reg-is-lo` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `lower95` | `number:3` | `0.198` |
| `reg-is-hi` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `upper95` | `number:3` | `1.136` |
| `reg-base-rmse` | `paper/tables/regime-table-one.csv` | `arm=baseline` | `rmse` | `number:2` | `8.74` |
| `reg-base-coverage` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=coverage` | `baseline` | `percent:2` | `72.14` |
| `reg-base-width` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=width` | `baseline` | `number:2` | `18.03` |
| `reg-hmm-rmse` | `paper/tables/regime-table-one.csv` | `arm=regime` | `rmse` | `number:2` | `8.78` |
| `reg-hmm-coverage` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=coverage` | `regime` | `percent:2` | `72.11` |
| `reg-hmm-width` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=width` | `regime` | `number:2` | `18.11` |
| `reg-block-days` | `paper/RUN_MANIFEST.json` | `regimeAblation` | `blockDays` | `number:0` | `10` |
| `time-inc-same` | `paper/tables/v33-cargo-verification.csv` | `metric=timeOnlyIncumbentMatches` | `value` | `number:0` | `182` |
| `r1-choice-changed` | `paper/tables/v33-cargo-verification.csv` | `metric=r1ChangedChoices` | `value` | `number:0` | `41` |
| `time-sign-pos` | `paper/tables/v33-cargo-verification.csv` | `metric=timePositive` | `value` | `number:0` | `41` |
| `time-sign-neg` | `paper/tables/v33-cargo-verification.csv` | `metric=timeNegative` | `value` | `number:0` | `0` |
| `cost-sign-pos` | `paper/tables/v33-cargo-verification.csv` | `metric=costPositive` | `value` | `number:0` | `0` |
| `cost-sign-neg` | `paper/tables/v33-cargo-verification.csv` | `metric=costNegative` | `value` | `number:0` | `41` |
| `shared-tail-cases` | `paper/tables/v33-cargo-verification.csv` | `metric=sharedTailCases` | `value` | `number:0` | `10` |
| `r1-unnecessary-n` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `unnecessaryInterventions` | `number:0` | `0` |
| `r1-assessable-n` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `assessableInterventions` | `number:0` | `41` |
| `r1-unnecessary` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `unnecessary` | `percent:1` | `0.0` |
