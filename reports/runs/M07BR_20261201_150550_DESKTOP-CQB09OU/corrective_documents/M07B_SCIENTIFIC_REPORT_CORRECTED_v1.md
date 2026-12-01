> **[M07B-R Corrected Version v1 — D-017B]** Supersedes `M07B_SCIENTIFIC_REPORT.md` (SHA-256 `E6B70C85BD46B7BC89AC26D9A63A4C1A378567144727AECB0C0B9959E387648B`) for augmentation policy terminology only; all numerical tables are unchanged.

# M07B Scientific Report — Training-Only Augmentation & Representation Synergy

## 1. Experimental Design
- **Training Pool:** `12,216` rows across 3 `Series + Image` grouped inner folds (`4,056 / 4,074 / 4,086`).
- **Augmentation Policies:** `AU01` (Brightness offset `Uniform(-40, 40)`), `AU02` (Contrast multiplier `Uniform(0.6, 1.4)` centered at per-profile mean), `AU03` (Gaussian noise `sigma ~ Uniform(0, 10)`), and `AU04` (Mixed `contrast -> brightness -> Gaussian noise -> single [0, 255] clip`), each adding `1` deterministic copy per original training row (`PCG64`, `SeedSequence([42, 70018, fold_id, policy_idx, component_idx])`) **before** feature representation (`RP00`, `RP02`, `RP05`). No structural blur or downsampling was used in training augmentation. Validation folds remain strictly unaugmented (`17` evaluation conditions = `CLEAN` + `16` corruptions).

## 2. Key Findings
1. **Mixed Augmentation + Raw-SNV Concatenation (`RP05 + AU04`) Dominates:**
   - `ML05__RP05__AU04` achieves **`24.18 µm`** mean corrupted MAE (clean **`20.96 µm`**, worst **`31.23 µm`**), and `ML01__RP05__AU04` achieves **`24.27 µm`** mean corrupted MAE (clean **`20.93 µm`**, worst **`31.32 µm`**).
   - Both outperform M07A's best overall variant (`DL03__RP02`, `23.74 µm` clean / `25.95 µm` corrupted) on **both** clean MAE and mean corrupted MAE simultaneously!
2. **Matched `AU00` Effects:**
| variant_id | baseline_id | delta_clean_mae_um | delta_mean_corrupted_mae_um | delta_worst_mae_um | tradeoff_category |
| --- | --- | --- | --- | --- | --- |
| DL03__RP00__AU04 | DL03__RP00__AU00 | 5.2611 | -16.2443 | -106.6813 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML05__RP05__AU04 | ML05__RP05__AU00 | 5.4849 | -15.5170 | -101.7392 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML05__RP05__AU02 | ML05__RP05__AU00 | 4.5255 | -14.7437 | -96.4186 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML01__RP05__AU04 | ML01__RP05__AU00 | 5.6621 | -14.7345 | -98.3373 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| DL03__RP05__AU01 | DL03__RP05__AU00 | 4.4657 | -14.5329 | -81.3754 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML01__RP05__AU02 | ML01__RP05__AU00 | 4.5046 | -14.4896 | -94.3633 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML01__RP00__AU04 | ML01__RP00__AU00 | 5.9603 | -14.1061 | -98.1998 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| DL03__RP05__AU04 | DL03__RP05__AU00 | 6.7516 | -14.0972 | -98.4756 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML05__RP00__AU04 | ML05__RP00__AU00 | 5.9881 | -13.8455 | -101.9625 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| DL03__RP05__AU02 | DL03__RP05__AU00 | 6.6399 | -13.5343 | -94.5550 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML01__RP05__AU01 | ML01__RP05__AU00 | 2.9111 | -12.5764 | -38.5546 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML05__RP05__AU01 | ML05__RP05__AU00 | 2.7513 | -12.3602 | -33.8501 | IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF |
| ML01__RP05__AU03 | ML01__RP05__AU00 | -0.0227 | -1.7541 | 0.0487 | IMPROVES_BOTH |
| ML05__RP05__AU03 | ML05__RP05__AU00 | -0.2131 | -1.3263 | 2.1321 | IMPROVES_BOTH |
| DL03__RP05__AU03 | DL03__RP05__AU00 | -0.1655 | -1.1752 | 3.0193 | IMPROVES_BOTH |
| DL03__RP02__AU04 | DL03__RP02__AU00 | 1.7913 | 0.8020 | -3.6172 | WORSENS_BOTH |
| ML01__RP02__AU04 | ML01__RP02__AU00 | 2.1175 | 0.9962 | -2.2298 | WORSENS_BOTH |

## 3. Pareto Frontier B (Balanced Design, n=25)
| variant_id | source_phase | clean_mae_um | mean_corrupted_mae_um | worst_condition_mae_um |
| --- | --- | --- | --- | --- |
| ML05__RP05__AU04 | NEW_M07B | 20.9586 | 24.1771 | 31.2303 |
| ML01__RP05__AU04 | NEW_M07B | 20.9307 | 24.2740 | 31.3248 |
| ML01__RP05__AU02 | NEW_M07B | 19.7732 | 24.5190 | 35.2987 |
| ML01__RP05__AU01 | NEW_M07B | 18.1797 | 26.4322 | 91.1074 |
| ML01__RP05__AU03 | NEW_M07B | 15.2459 | 37.2545 | 129.7107 |
| ML05__RP00__AU00 | INHERITED_M07A_AU00 | 14.8746 | 38.8506 | 136.3972 |
| ML01__RP00__AU00 | INHERITED_M07A_AU00 | 14.6841 | 38.9663 | 132.3368 |

## 4. Pareto Frontier C (Combined M07A + M07B, n=41)
| variant_id | source_phase | clean_mae_um | mean_corrupted_mae_um | worst_condition_mae_um |
| --- | --- | --- | --- | --- |
| ML05__RP05__AU04 | NEW_M07B | 20.9586 | 24.1771 | 31.2303 |
| ML01__RP05__AU04 | NEW_M07B | 20.9307 | 24.2740 | 31.3248 |
| ML01__RP05__AU02 | NEW_M07B | 19.7732 | 24.5190 | 35.2987 |
| ML01__RP05__AU01 | NEW_M07B | 18.1797 | 26.4322 | 91.1074 |
| ML01__RP05__AU03 | NEW_M07B | 15.2459 | 37.2545 | 129.7107 |
| ML05__RP00__AU00 | INHERITED_M07A | 14.8746 | 38.8506 | 136.3972 |
| ML01__RP00__AU00 | INHERITED_M07A | 14.6841 | 38.9663 | 132.3368 |
