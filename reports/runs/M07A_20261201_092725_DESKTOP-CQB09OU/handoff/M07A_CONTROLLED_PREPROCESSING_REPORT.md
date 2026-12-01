# M07A Controlled Brightness-Profile Preprocessing Report (M07A_20261201_092725_DESKTOP-CQB09OU)

## 1. Execution Summary
- **24 / 24** variants (`4` models × `6` representations) × `3` grouped inner folds = **`72 / 72`** fitted artifacts persisted & reload-verified; **`1,224 / 1,224`** fold-condition evaluations = **`4,984,128` OOF rows**, `0` failures.
- **Global Pareto Frontier (5 non-dominated variants):** `DL03__RP02` (`23.74 / 25.95`), `DL03__RP01` (`23.61 / 28.41`), `DL03__RP04` (`18.81 / 36.73`), `ML05__RP00` (`14.87 / 38.85`), `ML01__RP00` (`14.68 / 38.97`).

## 2. Matched RP00 Comparison Table (Pooled OOF, n=12,216)

| Variant | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst MAE (µm) | ΔClean (µm) | ΔCorrupted (µm) | Within Pareto | Category |
|---|---:|---:|---:|---:|---:|:---:|---|
| `ML01__RP02` | 23.7395 | 26.0086 | 32.4992 | +9.0554 | -12.9577 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML01__RP01` | 25.0397 | 28.9329 | 48.8204 | +10.3556 | -10.0335 | False | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML01__RP00` | 14.6841 | 38.9663 | 132.3368 | +0.0000 | +0.0000 | True | `BASELINE_RP00` |
| `ML01__RP05` | 15.2686 | 39.0085 | 129.6621 | +0.5845 | +0.0422 | False | `WORSENS_BOTH` |
| `ML01__RP04` | 24.1118 | 41.9776 | 95.3416 | +9.4277 | +3.0112 | False | `WORSENS_BOTH` |
| `ML01__RP03` | 25.7036 | 44.8032 | 104.9523 | +11.0195 | +5.8369 | False | `WORSENS_BOTH` |
| `ML05__RP02` | 24.7149 | 26.7154 | 33.9528 | +9.8403 | -12.1352 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML05__RP01` | 24.8658 | 29.3483 | 52.1509 | +9.9912 | -9.5024 | False | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML05__RP00` | 14.8746 | 38.8506 | 136.3972 | +0.0000 | +0.0000 | True | `BASELINE_RP00` |
| `ML05__RP05` | 15.4737 | 39.6941 | 132.9695 | +0.5991 | +0.8435 | False | `WORSENS_BOTH` |
| `ML05__RP04` | 26.1586 | 45.3574 | 96.0963 | +11.2840 | +6.5068 | False | `WORSENS_BOTH` |
| `ML05__RP03` | 25.7883 | 45.9817 | 98.3730 | +10.9137 | +7.1311 | False | `WORSENS_BOTH` |
| `ML06__RP02` | 26.9995 | 28.6239 | 33.5836 | +11.8565 | -11.7834 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML06__RP01` | 26.9856 | 31.4265 | 53.3101 | +11.8427 | -8.9808 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML06__RP05` | 15.6949 | 40.0193 | 126.8188 | +0.5519 | -0.3879 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `ML06__RP00` | 15.1429 | 40.4073 | 134.3863 | +0.0000 | +0.0000 | True | `BASELINE_RP00` |
| `ML06__RP04` | 28.4600 | 47.1052 | 95.3164 | +13.3171 | +6.6979 | False | `WORSENS_BOTH` |
| `ML06__RP03` | 28.6750 | 47.9837 | 103.9917 | +13.5321 | +7.5765 | False | `WORSENS_BOTH` |
| `DL03__RP02` | 23.7357 | 25.9545 | 36.0988 | +7.3027 | -15.0311 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `DL03__RP01` | 23.6119 | 28.4106 | 49.2731 | +7.1789 | -12.5749 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `DL03__RP04` | 18.8131 | 36.7250 | 104.2180 | +2.3801 | -4.2605 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `DL03__RP05` | 16.4459 | 39.1358 | 130.4313 | +0.0129 | -1.8498 | True | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `DL03__RP03` | 18.7253 | 39.8807 | 118.0244 | +2.2923 | -1.1049 | False | `IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF` |
| `DL03__RP00` | 16.4330 | 40.9856 | 138.3049 | +0.0000 | +0.0000 | True | `BASELINE_RP00` |
