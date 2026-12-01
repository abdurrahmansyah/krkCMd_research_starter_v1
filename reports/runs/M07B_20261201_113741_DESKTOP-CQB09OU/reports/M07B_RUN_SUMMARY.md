# M07B Run Summary — Controlled Training-Only Augmentation & Robust Representation Learning

- **Run ID:** `M07B_20261201_113741_DESKTOP-CQB09OU`
- **Governance:** `D-016A` through `D-016J` (`docs/DECISIONS.md`)
- **Scope Executed:**
  - `8` inherited `AU00` baselines from M07A (`ML01` & `DL03` across `RP00`/`RP02`/`RP05`; `ML05` across `RP00`/`RP05`).
  - `17` new training-augmented variants (`51` grouped inner-fold fitting procedures, `867` fold-condition evaluations, `3,530,424` new OOF prediction rows).
  - Zero validation/test partition exposure; `51 / 51` fitted artifacts persisted and reload-verified; `0` failures.
- **Verification:**
  - Independent NumPy MAE/RMSE recomputation: `PASS` (`3,530,424` rows, `max_mae_diff = 1.42e-14`, `max_rmse_diff = 1.42e-14`).

## Top-5 Balanced Design Variants (by Mean Corrupted OOF MAE)

| variant_id | source_phase | clean_mae_um | mean_corrupted_mae_um | worst_condition_mae_um | worst_condition_id |
| --- | --- | --- | --- | --- | --- |
| ML05__RP05__AU04 | NEW_M07B | 20.9586 | 24.1771 | 31.2303 | P08_bright_m40 |
| ML01__RP05__AU04 | NEW_M07B | 20.9307 | 24.2740 | 31.3248 | P08_bright_m40 |
| ML01__RP05__AU02 | NEW_M07B | 19.7732 | 24.5190 | 35.2987 | P08_bright_m40 |
| DL03__RP05__AU01 | NEW_M07B | 20.9116 | 24.6029 | 49.0559 | P10_contrast_06 |
| DL03__RP00__AU04 | NEW_M07B | 21.6941 | 24.7413 | 31.6236 | P08_bright_m40 |
