# DriftGuard-IoT: Synthetic Stream Evaluation Results for Delayed-Label Intrusion Detection

The results directory contains five CSV tables with headers and three JSON files. The scenarios are covariate and concept shift. For each scenario the seeds are 11, 22, 33, 44 and 55. Three classifiers and five policies reuse each stream. These 150 evaluations represent 900,000 prediction events on ten streams. Per-flow predictions and traces are absent. The software regenerates the streams and selected traces.

Each run uses 1,000 initial training flows, a gap of 200 and 6,000 evaluated flows. The shift follows the first 3,000 evaluated flows. Each tick groups 20 predictions. Labels have a five-tick delay and must be available strictly before prediction. Pair comparisons by scenario, seed and model. Shared streams make the 150 rows dependent.

## Data dictionary

- stream_results.csv (150 rows) — seed, scenario, model and policy identify a run. f1_pre, f1_post and f1_all are macro-F1 before, after and across the change. acc_post is post-change accuracy. refits and alarms are counts. refit_seconds is cumulative refitting time and wall_seconds is elapsed evaluation time. detect_delay_ticks and false_alarms summarize ADWIN detection within a 60-tick assessment horizon. delta_f1 compares post-change macro-F1 against frozen. delta_lo and delta_hi bound the paired block bootstrap interval (100-flow blocks, 500 draws). Empty fields indicate undefined or inapplicable values.
- summary_by_cell.csv (30 rows) — means across five seeds per scenario, model and policy. The suffix _sd denotes sample standard deviation. delta, refit_s, delay and fa summarize delta_f1, refit_seconds, detect_delay_ticks and false_alarms. ci_excl0 counts strictly positive lower bounds. Missing values are skipped.
- summary_by_policy.csv (10 rows) — means and sample deviations pooling the three models and five seeds per scenario and policy.
- recovery.csv (18 rows) — gain_vs_periodic_gain divides each adaptive policy's mean improvement over frozen by the periodic improvement over frozen. refit_seconds_ratio divides mean refit time by the periodic mean. Small denominators can magnify ratios.
- resource_results.csv (5 rows) — host benchmarks across five classifiers. fit_seconds measures training, size_kb is serialized size in KiB, p50 and p95 report latency percentiles in milliseconds for one row or a 256-row batch. throughput_rows_s reports rows per second. macro_f1_static scores a fixed model. noise_disagreement and noise_acc_drop measure prediction changes and accuracy loss under synthetic corruption.
- shap.json — feature importance before and after each shift and Jaccard overlap of the top three features.
- electrical_calcs.json — modeled circuit quantities with units in keys. No instrument readings are included.
- map_distances_km.json — illustrative geographic distances in kilometers. Dataset names are geographic references only.

For reuse, credit the creators, cite the version and record DOI when available, link the license and indicate changes.
