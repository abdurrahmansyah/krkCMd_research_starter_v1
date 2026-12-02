# Run 23 (M08A) Result Summary — Protocol B Multi-Paradigm Robustness Benchmark

- **Run ID:** `M08A_20261201_232116_DESKTOP-CQB09OU`
- **Status:** `COMPLETE` (`66 / 66` attempts executed; `62 / 66` `ACCEPTED`; `18,400.47 s` cumulative; `6,711,804` prediction rows; `20 / 22` complete pipelines scored).
- **Governance:** `D-021A`–`D-021L`, `EXP-020`. Zero package changes across all 9 `.venv*` environments (`env_unchanged=True`), zero protected file mutations (`protected_unchanged=True`).

## Honest Gate Rejections (`G08_RELOAD_PARITY`, No Retries)
- `SG06__RP00__AU00` fold 0: `FAILED_GATE` (`reload_max_diff_um = 3.0518e-5 > 1e-5`; folds 1–2 `ACCEPTED`).
- `FM03__RP00__AU00` folds 0–2: `FAILED_GATE` (`reload_max_diff_um = 6.1035e-5 > 1e-5` under CUDA AMP).

## Key Results (`19,098` OOF per condition)
- **Track I (Clean Baselines):** `B01 ML01__RP00__AU00` led clean accuracy (`14.799 µm` clean MAE, `CCC = 0.9737`), but all clean-trained baselines degraded sharply under corruption (`37.695–50.778 µm` mean corrupted MAE; `106.281–139.481 µm` worst-condition MAE on `P10_contrast_06`).
- **Track II (Enhancement Finalists):** `E10 HY03_SINGLE_RAW__RP00__AU04_UM01` (`HY03-V01`, 50 epochs) achieved the lowest mean corrupted MAE overall (`24.005 µm`) with `18.531 µm` clean MAE and `34.291 µm` worst-condition MAE, followed by `E03 ML01__RP05__AU04` (`20.602 / 24.157 µm`), `E04 ML05__RP05__AU04` (`20.753 / 24.206 µm`), and `E06 DL03__RP05__AU04` (`22.335 / 24.325 µm`).
- **Pareto Frontier A (`clean_mae_um`, `mean_corrupted_mae_um`):** `ML01__RP00__AU00`, `ML02__RP00__AU00`, and `HY03_SINGLE_RAW__RP00__AU04_UM01`.

## Review Deliverables in `for_review/`
- `M08A_review_package.zip` (`748,362` B, `44` members)
- `M08A_prediction_evidence_tree_boost.zip` (`46,728,171` B, `30` members)
- `M08A_prediction_evidence_deep_tabular.zip` (`23,712,607` B, `15` members)
- `M08A_prediction_evidence_hy03.zip` (`21,625,278` B, `12` members)
- `M08A_prediction_evidence_signal_foundation.zip` (`7,922,743` B, `5` members)
- `M08A_PREDICTION_ARCHIVE_INDEX.csv` & `SHA256SUMS.txt`
