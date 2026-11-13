# Numeric claims ledger

Each row supplies a displayed value in the manuscript. Repeated uses of the same claim use the same identifier.
CSV rows use unique equality selectors. JSON rows use dotted paths and zero-based array positions.
The last column preserves the exact committed source value. Displayed values use decimal half-even rounding. MAE and RMSE use two decimals, estimated percentages use one decimal, and unscaled USD in prose and the abstract uses whole dollars. Nominal protocol levels and counts retain their integer form. The median and p90 wait-cost-to-margin ratios use two decimal places in percent so small differences remain visible. The abstract's whole-percent range uses outward rounding of the smaller and larger observed rates. Tables labelled USD thousands retain two decimals.
Whitelisted mathematical constants are exempt only in equations. Protocol settings and case identifiers retain committed sources.
Run python docs/paper/check_claims.py from this checkout to verify the ledger and TeX values. The Exact source value column is checked alongside the rounded display.

| Claim | Source | Row | Column | Format | Value | Exact source value |
|---|---|---|---|---|---|---|
| `one` | `paper/tables/manuscript-settings.csv` | `parameter=one` | `value` | `number:0` | `1` | `1` |
| `pressure-max` | `paper/tables/manuscript-settings.csv` | `parameter=pressureUpper` | `value` | `number:0` | `100` | `100` |
| `pressure-baseline` | `paper/tables/manuscript-settings.csv` | `parameter=pressureBaseline` | `value` | `number:0` | `50` | `50` |
| `traffic-window` | `paper/tables/manuscript-settings.csv` | `parameter=trafficWindow` | `value` | `number:0` | `7` | `7` |
| `baseline-days` | `paper/tables/manuscript-settings.csv` | `parameter=indexBaselineDays` | `value` | `number:0` | `14` | `14` |
| `lag-one` | `paper/tables/manuscript-settings.csv` | `parameter=lagShort` | `value` | `number:0` | `1` | `1` |
| `lag-three` | `paper/tables/manuscript-settings.csv` | `parameter=lagMedium` | `value` | `number:0` | `3` | `3` |
| `v1-weather-lag` | `paper/tables/manuscript-settings.csv` | `parameter=v1WeatherLag` | `value` | `number:0` | `7` | `7` |
| `weather-lookahead` | `paper/tables/manuscript-settings.csv` | `parameter=archivedForwardDays` | `value` | `number:0` | `5` | `5` |
| `level50` | `paper/tables/manuscript-settings.csv` | `parameter=nominal50` | `value` | `number:0` | `50` | `50` |
| `level80` | `paper/tables/manuscript-settings.csv` | `parameter=nominal80` | `value` | `number:0` | `80` | `80` |
| `level90` | `paper/tables/manuscript-settings.csv` | `parameter=nominal90` | `value` | `number:0` | `90` | `90` |
| `alpha-cvar` | `paper/tables/manuscript-settings.csv` | `parameter=alphaCvar` | `value` | `number:2` | `0.95` | `0.95` |
| `ci-level` | `paper/tables/manuscript-settings.csv` | `parameter=confidenceLevel` | `value` | `number:0` | `95` | `95` |
| `priority` | `paper/tables/manuscript-settings.csv` | `parameter=priority` | `value` | `number:0` | `1` | `1` |
| `time-price` | `paper/tables/manuscript-settings.csv` | `parameter=timePrice` | `value` | `number:0` | `250` | `250` |
| `cif-factor` | `paper/tables/manuscript-settings.csv` | `parameter=insuredCifFactor` | `value` | `number:2` | `1.10` | `1.10` |
| `tail-threshold` | `paper/tables/manuscript-settings.csv` | `parameter=tailThreshold` | `value` | `number:0` | `10,000` | `10000` |
| `mc-threshold` | `paper/tables/manuscript-settings.csv` | `parameter=mcThreshold` | `value` | `number:0` | `25` | `25` |
| `e1-scrambles` | `paper/tables/manuscript-settings.csv` | `parameter=e1Scrambles` | `value` | `number:0` | `4` | `4` |
| `e1-draws` | `paper/tables/manuscript-settings.csv` | `parameter=e1PerScramble` | `value` | `number:0` | `512` | `512` |
| `e5-scrambles` | `paper/tables/manuscript-settings.csv` | `parameter=e5Scrambles` | `value` | `number:0` | `8` | `8` |
| `e5-draws` | `paper/tables/manuscript-settings.csv` | `parameter=e5PerScramble` | `value` | `number:0` | `2,048` | `2048` |
| `wait-median` | `paper/tables/manuscript-settings.csv` | `parameter=waitMedian` | `value` | `number:0` | `3` | `3` |
| `wait-slope` | `paper/tables/manuscript-settings.csv` | `parameter=waitSlope` | `value` | `number:2` | `0.36` | `0.36` |
| `ports` | `paper/data/e7-forecast-metadata.json` |  | `ports` | `number:0` | `12` | `12` |
| `panel-rows` | `paper/data/e7-forecast-metadata.json` |  | `panelRows` | `number:0` | `4,740` | `4740` |
| `panel-start` | `paper/data/e7-forecast-metadata.json` |  | `panelStart` | `literal` | `2025-09-03` | `2025-09-03` |
| `panel-end` | `paper/data/e7-forecast-metadata.json` |  | `panelEnd` | `literal` | `2026-10-02` | `2026-10-02` |
| `e7-train-end` | `paper/data/e7-forecast-metadata.json` |  | `trainTargetThrough` | `literal` | `2026-07-05` | `2026-07-05` |
| `e7-cal-start` | `paper/data/e7-forecast-metadata.json` |  | `calibrationOriginFrom` | `literal` | `2026-07-06` | `2026-07-06` |
| `e7-cal-end` | `paper/data/e7-forecast-metadata.json` |  | `calibrationTargetThrough` | `literal` | `2026-08-22` | `2026-08-22` |
| `e7-test-start` | `paper/data/e7-forecast-metadata.json` |  | `testOriginFrom` | `literal` | `2026-08-23` | `2026-08-23` |
| `e7-test-end` | `paper/data/e7-forecast-metadata.json` |  | `testOriginThrough` | `literal` | `2026-10-01` | `2026-10-01` |
| `horizons` | `paper/data/e7-forecast-metadata.json` |  | `horizonDays` | `number:0` | `10` | `10` |
| `test-rows` | `paper/data/e7-forecast-metadata.json` |  | `testRows` | `number:0` | `4,260` | `4260` |
| `folds` | `paper/data/forecast-v1-summary.json` | `summary` | `folds` | `number:0` | `5` | `5` |
| `gbm-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `mae` | `error` | `6.25` | `6.2494` |
| `gbm-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `rmse` | `error` | `8.48` | `8.48` |
| `gbm-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `coverage_80pct` | `percent` | `70.1` | `0.7007` |
| `gbm-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM history + calendar` | `interval_width` | `number:2` | `17.00` | `16.9996` |
| `wx-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `mae` | `error` | `6.28` | `6.2842` |
| `wx-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `rmse` | `error` | `8.54` | `8.5366` |
| `wx-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `coverage_80pct` | `percent` | `73.2` | `0.7319` |
| `wx-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM quantile` | `interval_width` | `number:2` | `17.38` | `17.3809` |
| `ens-mae` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `mae` | `error` | `6.36` | `6.3628` |
| `ens-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `rmse` | `error` | `8.70` | `8.6956` |
| `ens-cov` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `coverage_80pct` | `percent` | `87.3` | `0.8728` |
| `ens-width` | `paper/tables/forecast-v1-models.csv` | `model=Adaptive ensemble` | `interval_width` | `number:2` | `23.37` | `23.3673` |
| `hist-mae` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `mae` | `error` | `6.40` | `6.3968` |
| `hist-rmse` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `rmse` | `error` | `8.63` | `8.6308` |
| `hist-cov` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `coverage_80pct` | `percent` | `84.0` | `0.8404` |
| `hist-width` | `paper/tables/forecast-v1-models.csv` | `model=GBM history only` | `interval_width` | `number:2` | `21.54` | `21.5411` |
| `ridge-mae` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `mae` | `error` | `6.49` | `6.4893` |
| `ridge-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `rmse` | `error` | `8.46` | `8.4623` |
| `ridge-cov` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `coverage_80pct` | `percent` | `85.8` | `0.8585` |
| `ridge-width` | `paper/tables/forecast-v1-models.csv` | `model=Ridge quantile` | `interval_width` | `number:2` | `23.36` | `23.3567` |
| `pers-mae` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `mae` | `error` | `6.67` | `6.6735` |
| `pers-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `rmse` | `error` | `9.10` | `9.0992` |
| `pers-cov` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `coverage_80pct` | `percent` | `88.4` | `0.884` |
| `pers-width` | `paper/tables/forecast-v1-models.csv` | `model=Naive persistence` | `interval_width` | `number:2` | `26.13` | `26.1288` |
| `lag-mae` | `paper/tables/forecast-v1-models.csv` | `model=Seasonal naive (7d)` | `mae` | `error` | `8.42` | `8.4191` |
| `lag-rmse` | `paper/tables/forecast-v1-models.csv` | `model=Seasonal naive (7d)` | `rmse` | `error` | `11.29` | `11.2921` |
| `r5-q` | `paper/RUN_MANIFEST.json` | `selected` | `q` | `number:2` | `0.90` | `0.9` |
| `r5-epsilon` | `paper/RUN_MANIFEST.json` | `selected` | `epsilon` | `number:2` | `0.10` | `0.1` |
| `seed` | `paper/RUN_MANIFEST.json` |  | `seed` | `literal` | `20261112` | `20261112` |
| `cpu-threads` | `paper/RUN_MANIFEST.json` |  | `logicalCpus` | `number:0` | `24` | `24` |
| `bootstrap-count` | `paper/RUN_MANIFEST.json` |  | `bootstrapResamples` | `number:0` | `10,000` | `10000` |
| `e1e6-seconds` | `paper/RUN_MANIFEST.json` | `runtimeSeconds` | `total` | `number:2` | `209.87` | `209.8659190000035` |
| `e7-seconds` | `paper/RUN_MANIFEST.json` | `e7.runtimeSeconds` | `total` | `number:2` | `61.60` | `61.60095900000306` |
| `cargo-offered` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `offered` | `number:0` | `200` | `200` |
| `vessel-offered` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R1` | `offered` | `number:0` | `200` | `200` |
| `cargo-pairs` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `scored` | `number:0` | `182` | `182` |
| `vessel-pairs` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R1` | `scored` | `number:0` | `190` | `190` |
| `cargo-captured` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `captured` | `number:0` | `41` | `41` |
| `cargo-capturable` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `actIsBest` | `number:0` | `42` | `42` |
| `incumbent-cost` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=portwatch_robust` | `costUsdMean` | `usd` | `9,603` | `9602.746752844467` |
| `r1-cost` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `costUsdMean` | `usd` | `482` | `482.09104708330494` |
| `vessel-captured` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `captured` | `number:0` | `0` | `0` |
| `vessel-capturable` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `eligible` | `number:0` | `10` | `10` |
| `r5-capture-gate` | `paper/tables/r5-promotion.csv` | `split=test;metric=vesselCapture` | `threshold` | `percent:0` | `50` | `0.5` |
| `r2-native-pairs` | `paper/tables/e1-r2-support.csv` | `policy=R2` | `pairedCases` | `number:0` | `111` | `111` |
| `e4-extra-share` | `paper/tables/e4-cargo-blind.csv` | `metric=timeOnlyCostsMoreFraction` | `estimate` | `percent` | `22.5` | `0.22527472527472528` |
| `cargo-gain` | `paper/tables/e1-mechanism-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean;reference=R1` | `differenceVsReference` | `usd` | `9,121` | `9120.655705761163` |
| `abl-time-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `0.00` | `0.0` |
| `abl-time-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `lower95` | `number:2` | `0.00` | `0.0` |
| `abl-time-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=hoursMean` | `upper95` | `number:2` | `0.00` | `0.0` |
| `abl-time-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `0.00` | `0.0` |
| `abl-time-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `lower95` | `thousands:2` | `0.00` | `0.0` |
| `abl-time-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=time_only;metric=costUsdMean` | `upper95` | `thousands:2` | `0.00` | `0.0` |
| `cargo-r1-hours-delta` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `70.75` | `70.74959543918476` |
| `abl-r1-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `lower95` | `number:2` | `51.07` | `51.0686252983439` |
| `abl-r1-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=hoursMean` | `upper95` | `number:2` | `91.07` | `91.07446622623443` |
| `abl-r1-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `-9.12` | `-9120.655705761163` |
| `abl-r1-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `lower95` | `thousands:2` | `-12.05` | `-12046.798750070042` |
| `abl-r1-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R1;metric=costUsdMean` | `upper95` | `thousands:2` | `-6.37` | `-6365.860976894783` |
| `abl-r2-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `116.00` | `116.00384117055516` |
| `abl-r2-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `lower95` | `number:2` | `86.27` | `86.26999328933515` |
| `abl-r2-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=hoursMean` | `upper95` | `number:2` | `146.69` | `146.69033768121554` |
| `abl-r2-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `-14.95` | `-14954.58863467145` |
| `abl-r2-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `lower95` | `thousands:2` | `-19.45` | `-19445.288926470545` |
| `abl-r2-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R2;metric=costUsdMean` | `upper95` | `thousands:2` | `-10.73` | `-10731.880455830144` |
| `abl-r3-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `82.88` | `82.88302926243405` |
| `abl-r3-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `lower95` | `number:2` | `62.17` | `62.166733489368944` |
| `abl-r3-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=hoursMean` | `upper95` | `number:2` | `104.63` | `104.63044229901595` |
| `abl-r3-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `9.18` | `9180.390800627394` |
| `abl-r3-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `lower95` | `thousands:2` | `-4.00` | `-4000.9287437939233` |
| `abl-r3-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R3;metric=costUsdMean` | `upper95` | `thousands:2` | `24.78` | `24776.770301901168` |
| `abl-r4-d` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `differenceVsIncumbent` | `number:2` | `87.55` | `87.54575049431857` |
| `abl-r4-l` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `lower95` | `number:2` | `66.29` | `66.29408428620916` |
| `abl-r4-u` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=hoursMean` | `upper95` | `number:2` | `109.52` | `109.52077180031387` |
| `abl-r4-cd` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `differenceVsIncumbent` | `thousands:2` | `17.05` | `17054.045292722083` |
| `abl-r4-cl` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `lower95` | `thousands:2` | `1.16` | `1159.840120570011` |
| `abl-r4-cu` | `paper/tables/e1-ablation-paired.csv` | `domain=cargo;policy=R4;metric=costUsdMean` | `upper95` | `thousands:2` | `35.70` | `35696.87619286634` |
| `e2-independent` | `paper/tables/e2-stable-rank.csv` | `method=Independent PRNG` | `futuresPerOptionToStableRank` | `number:0` | `4,096` | `4096` |
| `e2-shared` | `paper/tables/e2-stable-rank.csv` | `method=CRN scrambled Sobol` | `futuresPerOptionToStableRank` | `number:0` | `512` | `512` |
| `se-ratio` | `paper/tables/manuscript-derived.csv` | `metric=seRatio` | `value` | `number:1` | `11.7` | `11.672536247910418` |
| `se-ratio-futures` | `paper/tables/manuscript-derived.csv` | `metric=seRatioFutures` | `value` | `number:0` | `65,536` | `65536` |
| `suez-s-min` | `paper/tables/manuscript-derived.csv` | `metric=suezSecondsMin` | `value` | `number:1` | `4.4` | `4.427951899997424` |
| `suez-s-max` | `paper/tables/manuscript-derived.csv` | `metric=suezSecondsMax` | `value` | `number:1` | `7.9` | `7.895212200004607` |
| `suez-n-min` | `paper/tables/manuscript-derived.csv` | `metric=suezFuturesMin` | `value` | `number:0` | `524,288` | `524288` |
| `suez-n-max` | `paper/tables/manuscript-derived.csv` | `metric=suezFuturesMax` | `value` | `number:0` | `1,048,576` | `1048576` |
| `e7-fixture-count` | `paper/tables/manuscript-derived.csv` | `metric=e7CaseCount` | `value` | `number:0` | `4` | `4` |
| `e7-fixture-switches` | `paper/tables/manuscript-derived.csv` | `metric=e7CaseSwitches` | `value` | `number:0` | `0` | `0` |
| `suez-flip-low` | `paper/tables/e3-break-even.csv` | `case=suez-time-critical;fromOptionId=keep;toOptionId=cape` | `lowerHours` | `number:1` | `229.5` | `229.5` |
| `suez-flip-high` | `paper/tables/e3-break-even.csv` | `case=suez-time-critical;fromOptionId=keep;toOptionId=cape` | `upperHours` | `number:1` | `243.0` | `243.0` |
| `e6-retain-min` | `paper/tables/e6-r5-gain.csv` | `scenario=Fuel shock` | `retainedFraction` | `percent` | `79.4` | `0.7944416604638195` |
| `e6-retain-max` | `paper/tables/e6-r5-gain.csv` | `scenario=Longer closure` | `retainedFraction` | `percent` | `104.1` | `1.0409771425527186` |
| `e7-mae` | `paper/tables/e7-coverage.csv` | `horizon=all;nominalPercent=80` | `medianMae` | `error` | `6.40` | `6.398549678780365` |
| `e5-reference-futures` | `paper/tables/e7-case-studies.csv` | `case=s10-meridian` | `referenceFutures` | `number:0` | `4,096` | `4096` |
| `e7-r1-switches` | `paper/tables/e7-cargo-decisions.csv` | `rule=R1` | `switches` | `number:0` | `0` | `0` |
| `e7-cargo-pairs` | `paper/tables/e7-cargo-decisions.csv` | `rule=R1` | `pairs` | `number:0` | `182` | `182` |
| `tbl-cargo-portwatch-robust-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `20.9` | `0.2087912087912088` |
| `tbl-cargo-portwatch-robust-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretP90Usd` | `estimate` | `number:0` | `44,395` | `44394.6074052594` |
| `tbl-cargo-portwatch-robust-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,251` | `89250.60791275659` |
| `tbl-cargo-portwatch-robust-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5139` | `cargo-5139` |
| `tbl-cargo-portwatch-robust-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=portwatch_robust;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` | `346464.12155536487` |
| `tbl-cargo-time-only-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `20.9` | `0.2087912087912088` |
| `tbl-cargo-time-only-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretP90Usd` | `estimate` | `number:0` | `44,395` | `44394.6074052594` |
| `tbl-cargo-time-only-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,251` | `89250.60791275659` |
| `tbl-cargo-time-only-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5139` | `cargo-5139` |
| `tbl-cargo-time-only-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=time_only;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` | `346464.12155536487` |
| `tbl-cargo-time-only-var` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `exceedanceRate` | `percent` | `4.9` | `0.04945054945054945` |
| `tbl-cargo-time-only-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` | `0.9728212200143598` |
| `tbl-cargo-r1-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `0.5` | `0.005494505494505495` |
| `tbl-cargo-r1-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-cargo-r1-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretWorstUsd` | `estimate` | `number:0` | `87,741` | `87740.5705691615` |
| `tbl-cargo-r1-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5198` | `cargo-5198` |
| `tbl-cargo-r1-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R1;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `346,464` | `346464.12155536487` |
| `tbl-cargo-r1-var` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `exceedanceRate` | `percent` | `4.9` | `0.04945054945054945` |
| `tbl-cargo-r1-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` | `0.9728212200143598` |
| `tbl-cargo-r2-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `0.0` | `0.0` |
| `tbl-cargo-r2-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-cargo-r2-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=costRegretWorstUsd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-cargo-r2-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R2;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `128,526` | `128526.14327348466` |
| `tbl-cargo-r2-var` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `exceedanceRate` | `percent` | `3.6` | `0.036036036036036036` |
| `tbl-cargo-r2-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `kupiecPValue` | `number:3` | `0.478` | `0.4783406872121293` |
| `tbl-cargo-r3-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `4.4` | `0.04395604395604396` |
| `tbl-cargo-r3-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-cargo-r3-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretWorstUsd` | `estimate` | `number:0` | `759,546` | `759545.9154191514` |
| `tbl-cargo-r3-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5136` | `cargo-5136` |
| `tbl-cargo-r3-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `572,489` | `572488.6634831452` |
| `tbl-cargo-r3-var` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `exceedanceRate` | `percent` | `4.9` | `0.04945054945054945` |
| `tbl-cargo-r3-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `kupiecPValue` | `number:3` | `0.973` | `0.9728212200143598` |
| `tbl-cargo-r4-over` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `5.5` | `0.054945054945054944` |
| `tbl-cargo-r4-p90` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-cargo-r4-worst` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretWorstUsd` | `estimate` | `number:0` | `759,546` | `759545.9154191514` |
| `tbl-cargo-r4-case` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `cargo-5136` | `cargo-5136` |
| `tbl-cargo-r4-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `620,786` | `620786.3247138249` |
| `tbl-cargo-r4-var` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `exceedanceRate` | `percent` | `4.4` | `0.04395604395604396` |
| `tbl-cargo-r4-kupiec` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `kupiecPValue` | `number:3` | `0.703` | `0.7027202154489347` |
| `tbl-vessel-portwatch-robust-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `1.6` | `0.015789473684210527` |
| `tbl-vessel-portwatch-robust-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-vessel-portwatch-robust-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretWorstUsd` | `estimate` | `number:0` | `16,850` | `16850.0` |
| `tbl-vessel-portwatch-robust-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5015` | `vessel-5015` |
| `tbl-vessel-portwatch-robust-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=portwatch_robust;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `72,409` | `72409.21052631579` |
| `tbl-vessel-r1-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `1.6` | `0.015789473684210527` |
| `tbl-vessel-r1-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretP90Usd` | `estimate` | `number:0` | `0` | `0.0` |
| `tbl-vessel-r1-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretWorstUsd` | `estimate` | `number:0` | `16,850` | `16850.0` |
| `tbl-vessel-r1-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5015` | `vessel-5015` |
| `tbl-vessel-r1-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R1;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `72,409` | `72409.21052631579` |
| `tbl-vessel-r3-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `13.2` | `0.13157894736842105` |
| `tbl-vessel-r3-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretP90Usd` | `estimate` | `number:0` | `39,512` | `39512.49999999999` |
| `tbl-vessel-r3-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretWorstUsd` | `estimate` | `number:0` | `104,250` | `104250.0` |
| `tbl-vessel-r3-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5046` | `vessel-5046` |
| `tbl-vessel-r3-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R3;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `92,547` | `92547.36842105263` |
| `tbl-vessel-r4-over` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=probabilityCostRegretOver10000` | `estimate` | `percent` | `10.5` | `0.10526315789473684` |
| `tbl-vessel-r4-p90` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretP90Usd` | `estimate` | `number:0` | `19,292` | `19292.499999999945` |
| `tbl-vessel-r4-worst` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretWorstUsd` | `estimate` | `number:0` | `89,175` | `89175.0` |
| `tbl-vessel-r4-case` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=costRegretWorstUsd` | `worstCaseIds` | `literal` | `vessel-5076` | `vessel-5076` |
| `tbl-vessel-r4-cvar` | `paper/tables/e1-cost-tails.csv` | `domain=vessel;policy=R4;metric=realisedCostCvar95Usd` | `estimate` | `number:0` | `92,447` | `92447.36842105263` |
| `var-confidence` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `confidence` | `percent:0` | `95` | `0.95` |
| `worst-probability` | `paper/tables/e1-worst-cargo-cases.csv` | `case=cargo-5136` | `modelRegretGeObservedProbability` | `percent` | `29.9` | `0.2986335754394531` |
| `worst-share-r3` | `paper/tables/e1-worst-cargo-cvar-influence.csv` | `rule=R3;case=cargo-5136` | `fractionOfCvar` | `percent` | `17.3` | `0.17269361404333886` |
| `worst-share-r4` | `paper/tables/e1-worst-cargo-cvar-influence.csv` | `rule=R4;case=cargo-5136` | `fractionOfCvar` | `percent` | `15.9` | `0.15925791590418947` |
| `knot-low` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailLowerProbability` | `value` | `percent:0` | `10` | `0.10` |
| `knot-mid` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailMedianProbability` | `value` | `percent:0` | `50` | `0.50` |
| `knot-high` | `paper/tables/v3-protocol-settings.csv` | `parameter=tailUpperProbability` | `value` | `percent:0` | `90` | `0.90` |
| `knot-h-low` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackLowerHours` | `value` | `number:0` | `0` | `0` |
| `knot-h-mid` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackMedianHours` | `value` | `number:0` | `3` | `3` |
| `knot-h-high` | `paper/tables/v3-protocol-settings.csv` | `parameter=fallbackUpperHours` | `value` | `number:0` | `12` | `12` |
| `sampler-r3-switches` | `paper/tables/v3-sampler-comparisons.csv` | `comparison=E1 fallback tails;rule=R3` | `switches` | `number:0` | `1` | `1` |
| `margin-median` | `paper/tables/v3-margin-summary.csv` | `metric=marginUsdMedian` | `value` | `number:0` | `21,371` | `21371.38475391169` |
| `margin-ratio-med` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioMedian` | `value` | `percent:2` | `0.04` | `0.00037234001598657294` |
| `margin-ratio-p90` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioP90` | `value` | `percent:2` | `0.65` | `0.006472225577447973` |
| `margin-ratio-max` | `paper/tables/v3-margin-summary.csv` | `metric=absoluteRatioMax` | `value` | `percent` | `23.3` | `0.2333954242515527` |
| `margin-positive` | `paper/tables/v3-margin-summary.csv` | `metric=positiveMargins` | `value` | `number:0` | `181` | `181.0` |
| `margin-wait` | `paper/tables/v3-margin-summary.csv` | `metric=originalWaitShareMedian` | `value` | `percent` | `0.3` | `0.003039491040943545` |
| `margin-cargo` | `paper/tables/v3-margin-summary.csv` | `metric=originalCargoShareMedian` | `value` | `percent` | `67.8` | `0.6779829495542846` |
| `grid-one` | `paper/tables/v3-protocol-settings.csv` | `parameter=stressOnePct` | `value` | `percent:0` | `1` | `0.01` |
| `rolling-days` | `paper/tables/v3-protocol-settings.csv` | `parameter=rollingLookbackDays` | `value` | `number:0` | `48` | `48` |
| `shift-cov-50` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=50` | `coverage` | `percent` | `50.1` | `0.5009803921568627` |
| `shift-cov-80` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=80` | `coverage` | `percent` | `78.6` | `0.7862745098039216` |
| `shift-cov-90` | `paper/tables/v3-forecast-shift.csv` | `variant=calibration;lead=all;nominalPercent=90` | `coverage` | `percent` | `87.5` | `0.8750980392156863` |
| `cal-base-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `coverage` | `percent` | `37.8` | `0.3779342723004695` |
| `cal-base-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.58` | `7.580867282949252` |
| `cal-base-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.74` | `21.736611615652162` |
| `cal-static-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `coverage` | `percent` | `38.9` | `0.38873239436619716` |
| `cal-static-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.96` | `7.95508426240026` |
| `cal-static-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.64` | `21.642097935708403` |
| `cal-rolling-50-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `coverage` | `percent` | `38.6` | `0.3856807511737089` |
| `cal-rolling-50-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `meanWidth` | `number:2` | `7.84` | `7.842240625875481` |
| `cal-rolling-50-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=50` | `meanIntervalScore` | `number:2` | `21.67` | `21.67390369252406` |
| `cal-base-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `coverage` | `percent` | `72.1` | `0.7213615023474178` |
| `cal-base-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `18.03` | `18.03193978050396` |
| `cal-base-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.53` | `31.533308967137042` |
| `cal-static-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `coverage` | `percent` | `75.1` | `0.7511737089201878` |
| `cal-static-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `19.32` | `19.316228909417095` |
| `cal-static-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.05` | `31.05097533098676` |
| `cal-rolling-80-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `coverage` | `percent` | `73.8` | `0.7380281690140845` |
| `cal-rolling-80-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `meanWidth` | `number:2` | `18.76` | `18.761300619519925` |
| `cal-rolling-80-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=80` | `meanIntervalScore` | `number:2` | `31.27` | `31.27231476570189` |
| `cal-base-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `coverage` | `percent` | `84.6` | `0.8460093896713615` |
| `cal-base-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `23.88` | `23.881633285529627` |
| `cal-base-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=base;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `38.12` | `38.12009461475634` |
| `cal-static-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `coverage` | `percent` | `89.4` | `0.893661971830986` |
| `cal-static-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `26.82` | `26.820298259851757` |
| `cal-static-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=static;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `37.23` | `37.227138002698354` |
| `cal-rolling-90-cov` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `coverage` | `percent` | `86.9` | `0.8687793427230047` |
| `cal-rolling-90-width` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `meanWidth` | `number:2` | `25.18` | `25.180970768046976` |
| `cal-rolling-90-score` | `paper/tables/v3-forecast-intervals.csv` | `variant=rolling;lead=all;nominalPercent=90` | `meanIntervalScore` | `number:2` | `37.92` | `37.91579589184632` |
| `cargo-agreement` | `paper/RUN_MANIFEST.json` | `cargoChoiceAgreement` | `matchingChoices` | `number:0` | `182` | `182` |
| `vessel-inc-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=portwatch_robust` | `hoursMean` | `number:2` | `1.05` | `1.0484210526315796` |
| `vessel-r3-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R3` | `hoursMean` | `number:2` | `30.28` | `30.278947368421054` |
| `vessel-r4-time` | `paper/tables/e1-policy.csv` | `domain=vessel;policy=R4` | `hoursMean` | `number:2` | `22.17` | `22.16684210526316` |
| `wilcoxon-time` | `paper/tables/e1-signed-rank.csv` | `domain=cargo;policy=R1;regret=hours` | `pTwoSided` | `scientific:1` | `1.7\times 10^{-10}` | `1.701548815822331e-10` |
| `wilcoxon-cost` | `paper/tables/e1-signed-rank.csv` | `domain=cargo;policy=R1;regret=costUsd` | `pTwoSided` | `scientific:1` | `1.7\times 10^{-10}` | `1.701548815822331e-10` |
| `e4-extra-mean` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `estimate` | `number:0` | `40,487` | `40486.81313289101` |
| `e4-extra-lo` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `lower95` | `number:0` | `33,841` | `33841.16586784816` |
| `e4-extra-hi` | `paper/tables/e4-cargo-blind.csv` | `metric=meanExtraUsdWhenMore` | `upper95` | `number:0` | `47,057` | `47057.051228752454` |
| `abstract-se-ratio` | `paper/tables/manuscript-derived.csv` | `metric=seRatio` | `value` | `number:1` | `11.7` | `11.672536247910418` |
| `wait-mechanism-mean` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `meanWaitDeltaMedianAbsUsd` | `number:0` | `167` | `166.98278725183835` |
| `wait-mechanism-tail` | `paper/tables/v31-wait-mechanism.csv` | `k=3.0;m=1` | `tailWaitDeltaMedianAbsUsd` | `number:0` | `729` | `729.3244405017831` |
| `var-count-r1-90` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.9` | `exceedances` | `number:0` | `15` | `15` |
| `var-count-r1-95` | `paper/tables/e1-cargo-var.csv` | `rule=R1;confidence=0.95` | `exceedances` | `number:0` | `9` | `9` |
| `var-count-r2-90` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.9` | `exceedances` | `number:0` | `7` | `7` |
| `var-count-r2-95` | `paper/tables/e1-cargo-var.csv` | `rule=R2;confidence=0.95` | `exceedances` | `number:0` | `4` | `4` |
| `var-count-r3-90` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.9` | `exceedances` | `number:0` | `16` | `16` |
| `var-count-r3-95` | `paper/tables/e1-cargo-var.csv` | `rule=R3;confidence=0.95` | `exceedances` | `number:0` | `9` | `9` |
| `var-count-r4-90` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.9` | `exceedances` | `number:0` | `15` | `15` |
| `var-count-r4-95` | `paper/tables/e1-cargo-var.csv` | `rule=R4;confidence=0.95` | `exceedances` | `number:0` | `8` | `8` |
| `var-count-time-only-90` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.9` | `exceedances` | `number:0` | `17` | `17` |
| `var-count-time-only-95` | `paper/tables/e1-cargo-var.csv` | `rule=time_only;confidence=0.95` | `exceedances` | `number:0` | `9` | `9` |
| `var-count-r2-90-expected` | `paper/tables/v31-var-expected.csv` | `rule=R2;confidence=0.9` | `expectedCount` | `number:0` | `11` | `11.1` |
| `var-count-r2-95-expected` | `paper/tables/v31-var-expected.csv` | `rule=R2;confidence=0.95` | `expectedCount` | `number:0` | `6` | `5.55` |
| `var-count-r3-90-expected` | `paper/tables/v31-var-expected.csv` | `rule=R3;confidence=0.9` | `expectedCount` | `number:0` | `18` | `18.2` |
| `var-count-r3-95-expected` | `paper/tables/v31-var-expected.csv` | `rule=R3;confidence=0.95` | `expectedCount` | `number:0` | `9` | `9.10` |
| `twin-q-test` | `data/research_release/capabilities/constrained_rl_report.json` | `test.3` | `meanReward` | `number:2` | `-211.99` | `-211.994` |
| `twin-lookahead-test` | `data/research_release/capabilities/constrained_rl_report.json` | `test.2` | `meanReward` | `number:2` | `-179.31` | `-179.314` |
| `twin-test-n` | `data/research_release/capabilities/constrained_rl_report.json` | `test.3` | `episodes` | `number:0` | `100` | `100` |
| `reg-mae-base` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `baseline` | `error` | `6.40` | `6.398549678780365` |
| `reg-mae` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `regime` | `error` | `6.43` | `6.427106035552143` |
| `reg-mae-delta` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `delta` | `error` | `0.03` | `0.028556356771779118` |
| `reg-mae-lo` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `lower95` | `error` | `-0.03` | `-0.03379734696515343` |
| `reg-mae-hi` | `paper/tables/regime-ablation.csv` | `lead=all;variant=point;nominalPercent=0;metric=mae` | `upper95` | `error` | `0.12` | `0.11917268703319371` |
| `reg-is-delta` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `delta` | `error` | `0.63` | `0.6298697037122896` |
| `reg-is-lo` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `lower95` | `error` | `0.20` | `0.19773260038330928` |
| `reg-is-hi` | `paper/tables/regime-ablation.csv` | `lead=all;variant=static;nominalPercent=80;metric=intervalScore` | `upper95` | `error` | `1.14` | `1.1358909556977212` |
| `reg-base-rmse` | `paper/tables/regime-table-one.csv` | `arm=baseline` | `rmse` | `error` | `8.74` | `8.736931652104838` |
| `reg-base-coverage` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=coverage` | `baseline` | `percent` | `72.1` | `0.7213615023474178` |
| `reg-base-width` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=width` | `baseline` | `number:2` | `18.03` | `18.03193978050396` |
| `reg-hmm-rmse` | `paper/tables/regime-table-one.csv` | `arm=regime` | `rmse` | `error` | `8.78` | `8.775762365325559` |
| `reg-hmm-coverage` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=coverage` | `regime` | `percent` | `72.1` | `0.7211267605633803` |
| `reg-hmm-width` | `paper/tables/regime-ablation.csv` | `lead=all;variant=raw;nominalPercent=80;metric=width` | `regime` | `number:2` | `18.11` | `18.105669941068033` |
| `reg-block-days` | `paper/RUN_MANIFEST.json` | `regimeAblation` | `blockDays` | `number:0` | `10` | `10` |
| `time-inc-same` | `paper/tables/v33-cargo-verification.csv` | `metric=timeOnlyIncumbentMatches` | `value` | `number:0` | `182` | `182` |
| `r1-choice-changed` | `paper/tables/v33-cargo-verification.csv` | `metric=r1ChangedChoices` | `value` | `number:0` | `41` | `41` |
| `time-sign-pos` | `paper/tables/v33-cargo-verification.csv` | `metric=timePositive` | `value` | `number:0` | `41` | `41` |
| `time-sign-neg` | `paper/tables/v33-cargo-verification.csv` | `metric=timeNegative` | `value` | `number:0` | `0` | `0` |
| `cost-sign-pos` | `paper/tables/v33-cargo-verification.csv` | `metric=costPositive` | `value` | `number:0` | `0` | `0` |
| `cost-sign-neg` | `paper/tables/v33-cargo-verification.csv` | `metric=costNegative` | `value` | `number:0` | `41` | `41` |
| `shared-tail-cases` | `paper/tables/v33-cargo-verification.csv` | `metric=sharedTailCases` | `value` | `number:0` | `10` | `10` |
| `r1-unnecessary-n` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `unnecessaryInterventions` | `number:0` | `0` | `0` |
| `r1-assessable-n` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `assessableInterventions` | `number:0` | `41` | `41` |
| `r1-unnecessary` | `paper/tables/e1-policy.csv` | `domain=cargo;policy=R1` | `unnecessary` | `percent` | `0.0` | `0.0` |
| `abstract-tail-low` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R3;metric=probabilityCostRegretOver10000` | `estimate` | `percent-floor` | `4` | `0.04395604395604396` |
| `abstract-tail-high` | `paper/tables/e1-cost-tails.csv` | `domain=cargo;policy=R4;metric=probabilityCostRegretOver10000` | `estimate` | `percent-ceil` | `6` | `0.054945054945054944` |
| `port-value-n` | `paper/tables/port-value-settings.csv` | `parameter=cases` | `value` | `number:0` | `200` | `200` |
| `port-value-major` | `paper/tables/port-value-settings.csv` | `parameter=allMajorHours` | `value` | `number:2` | `23.55` | `23.55` |
| `port-value-container` | `paper/tables/port-value-settings.csv` | `parameter=containerHours` | `value` | `number:2` | `8.35` | `8.35` |
| `port-value-r1-gain-est` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=value-static;metric=costMean` | `estimate` | `usd` | `985` | `985.2138333588254` |
| `port-value-r1-gain-lo` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=value-static;metric=costMean` | `lower95` | `usd` | `174` | `174.35757478933255` |
| `port-value-r1-gain-hi` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=value-static;metric=costMean` | `upper95` | `usd` | `1,913` | `1913.4891402807386` |
| `port-value-r1-gap-est` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=gap-static;metric=costMean` | `estimate` | `usd` | `53` | `53.06876185351286` |
| `port-value-r1-gap-lo` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=gap-static;metric=costMean` | `lower95` | `usd` | `0` | `0.0` |
| `port-value-r1-gap-hi` | `paper/tables/port-value-contrasts.csv` | `rule=R1;contrast=gap-static;metric=costMean` | `upper95` | `usd` | `149` | `149.04674223573772` |
| `port-value-r1-switch` | `paper/tables/port-value-choices.csv` | `rule=R1;arm=static` | `switchVsFallback` | `number:0` | `8` | `8` |
| `port-value-r3-gain-est` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=value-static;metric=costMean` | `estimate` | `usd` | `770` | `769.6164445403826` |
| `port-value-r3-gain-lo` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=value-static;metric=costMean` | `lower95` | `usd` | `102` | `101.81173979804922` |
| `port-value-r3-gain-hi` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=value-static;metric=costMean` | `upper95` | `usd` | `1,556` | `1556.2983374956432` |
| `port-value-r3-gap-est` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=gap-static;metric=costMean` | `estimate` | `usd` | `269` | `268.66615067195556` |
| `port-value-r3-gap-lo` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=gap-static;metric=costMean` | `lower95` | `usd` | `1` | `1.1610082440877152` |
| `port-value-r3-gap-hi` | `paper/tables/port-value-contrasts.csv` | `rule=R3;contrast=gap-static;metric=costMean` | `upper95` | `usd` | `723` | `723.2134403077059` |
| `port-value-r3-switch` | `paper/tables/port-value-choices.csv` | `rule=R3;arm=static` | `switchVsFallback` | `number:0` | `7` | `7` |
