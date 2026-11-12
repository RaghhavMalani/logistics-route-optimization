# IEEE paper v2 change log

Version 1 asked how accurately a call-pressure index could be forecast. Version 2 follows that forecast into a cargo-aware Monte Carlo decision comparison. A fixed-fit conformal experiment improves empirical coverage but leaves the synthetic option rankings unchanged. The largest observed decision effect comes from pricing cargo exposure, with higher time regret as the trade-off.

| Section | Changes from v1 |
|---|---|
| Title, abstract, keywords | Adopted the broader requested title and kept all five authors, their order and affiliation. Added the forecasting and conformal results, paired synthetic cargo result, E6 stress retention, E2 numerical comparison and the zero-switch E7 result. |
| Introduction and related work | Added Suez, Red Sea and Hormuz motivation and four specific contributions. Expanded the bibliography to cover AIS and berth analytics, conformal intervals, decision rules and randomized quasi-Monte Carlo. |
| System overview | Added a vector architecture diagram tracing timestamped source inputs through forecasting, simulation and Company → Port → Vessel review. |
| Forecasting | Preserved the seven-model comparison and call-pressure definition. Identified `weather_forward_load` as a look-ahead feature. Added horizon-wise split conformal calibration with a model fitted before validation. Distinguished the v1 reporting fit from the fixed E7 fit. |
| Decisions | Added consignment and voyage loss equations, cost-completeness rules, shared Sobol sampling, stopping, all five rules, and the registered promotion criteria. The wait mapping in E7 is an explicitly illustrative overlay. |
| Setup | Added corpus sizes, shared support, paired bootstrap, Wilcoxon convention, seed, reproduction, hardware and runtimes. Documented the difference between E1 hidden outcomes and E5 simulated reference futures. |
| Results | Added E1 time and cost ablations, full-support R2 fallback evidence, the E2 variance comparison, E3 break-even, E4 cargo-blind comparison, E5 fixtures and Suez convergence, E6 retention and E7 coverage and decision comparisons. Added vector figures for the main forecasts, E7 coverage, the E1 frontier, E2 precision and E3 sensitivity. Detailed per-port, horizon, case and tail results are in the committed CSV supplement. |
| Discussion and limitations | Reported exact R1/R5 option agreement, the failed R5 capture gate, the selected vessel cases' weak ex-ante support, the realised tails of R3 and R4, the time–cost trade-off, source publication lag, synthetic truth circularity, and the limited scope of the E6/E7 results. |
| Conclusion and availability | Added prospective forecast logging and verification, independent berth and cargo outcomes, contract data, live AIS licensing, and testing of the proposed regime-aware TFT. Mapped manuscript values to committed evidence and checked bibliography entries. |

## Claims adjusted to match the evidence

- The v1 reporting fit covered 70.07% at nominal 80%. E7 uses an earlier fit to leave a separate calibration period, so its paired comparison is 72.14% to 75.12%. The recalibrated interval still under-covers.
- The E1 and E5 inputs originally used assumed berth waits. E7 overlays historical pressure quantiles by lead time and keeps the scoring outcomes fixed. It measures sensitivity of synthetic decisions and provides no validation of real berth-wait probabilities.
- The paired E7 regret change is USD 0 [0, 0] for R1 on the frozen cargo cases and for each case study. The point-mass interval follows from identical choices on these pairs.
- The retained Suez stress runs took 4.4–7.9 seconds on the recorded machine. These replace the approximate 6–10 second range in the brief.
- R1 and R5 make identical decisions in the held-out E1 comparisons. The hybrid gate failed the vessel capture requirement. The estimated cost reduction is a synthetic result from the cargo objective.

## Reproduction

Run the commands from the `paper/v2` worktree. Use Python 3.12 with `requirements-paper.txt` for decision experiments. Set up a separate forecast interpreter with the core dependencies and NumPy 2.4.6, pandas 3.0.3 and scikit-learn 1.9.0. Replace the forecast interpreter path below with its full path.

```powershell
$env:OMP_NUM_THREADS = '4'
python scripts/paper_experiments.py --all --seed 20261112 --output work/paper-reproduction
python scripts/paper_experiments.py --e7 --seed 20261112 --output work/paper-reproduction --forecast-python '<forecast Python path>'
python docs/paper/check_claims.py
```

The output directory contains the rebuilt evidence and manifest. The checked manuscript uses the committed results, including their original machine timings. The conference source uses `refs.bib`, `claims-values.tex`, and the vector PDFs in `paper/figures`. The LaTeX editor’s local mirror includes the same figure files.
