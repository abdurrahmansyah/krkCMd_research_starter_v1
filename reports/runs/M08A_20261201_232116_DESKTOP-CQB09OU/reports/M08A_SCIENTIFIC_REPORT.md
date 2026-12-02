# M08A Scientific Report — Frozen Multi-Paradigm Benchmark & Protocol B Evaluation

- **Run ID:** `M08A_20261201_232116_DESKTOP-CQB09OU`
- **Protocol:** Protocol B (`protocol_b_series_image_3fold.csv`, `19,098` observations: `4,900` zero-width, `14,198` positive-width; `0` `image_group` cross-fold leakage)
- **Conditions:** `17` (`CLEAN` + `P01–P16`), fresh fold-local `AU04` (`namespace=80023`)
- **Execution Summary:** `66/66` authorized attempts executed (`18,400.47 s` cumulative vs `57,600 s` cap); `62/66` `ACCEPTED` (`6,711,804` prediction rows), covering `20/22` complete pipelines (`11/11` Track II finalists, `11/13` Track I baselines).
- **Honest Gate Rejections (No Retries per D-021G/D-021K):**
  - `SG06__RP00__AU00` fold 0: `FAILED_GATE` (`G08_RELOAD_PARITY`: `reload_max_diff_um = 3.05e-5 > 1e-5`; folds 1–2 `ACCEPTED`).
  - `FM03__RP00__AU00` folds 0–2: `FAILED_GATE` (`G08_RELOAD_PARITY`: `reload_max_diff_um = 6.10e-5 > 1e-5` under CUDA AMP).

## Key Scientific Findings (No Composite Weighting)
1. **Track I Clean Accuracy Winner:** `B01 ML01__RP00__AU00` (`Extra Trees`) achieved `14.799 um` clean MAE (`CCC = 0.9737`), but degraded to `39.046 um` mean corrupted MAE and `132.782 um` worst-condition MAE (`P10_contrast_06`).
2. **Track II Robustness Winner:** `E10 HY03_SINGLE_RAW__RP00__AU04_UM01` (`HY03-V01`, 50 epochs) achieved the lowest mean corrupted MAE (`24.005 um`, `18.531 um` clean MAE, `34.291 um` worst-condition MAE), outperforming `E03 ML01__RP05__AU04` (`24.157 um` corrupted, `20.602 um` clean), `E04 ML05__RP05__AU04` (`24.206 um` corrupted, `20.753 um` clean), and `E06 DL03__RP05__AU04` (`24.325 um` corrupted, `22.335 um` clean).
3. **Pareto Frontier A (`clean_mae_um` vs `mean_corrupted_mae_um`):** Only 3 pipelines are Pareto-efficient: `ML01__RP00__AU00`, `ML02__RP00__AU00`, and `HY03_SINGLE_RAW__RP00__AU04_UM01`.
4. **Independent Verification:** Pure-NumPy metric recomputation matched all `20` scored pipelines (`max_abs_diff <= 1e-12`).
