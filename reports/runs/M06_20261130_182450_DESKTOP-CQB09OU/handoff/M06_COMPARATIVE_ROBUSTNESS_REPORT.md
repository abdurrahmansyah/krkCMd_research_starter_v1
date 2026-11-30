# M06 Comparative Robustness Report (M06_20261130_182450_DESKTOP-CQB09OU)

## 1. Executive Findings
- **13 / 15** full-sweep models passed artifact readiness & clean-prediction parity and completed all **16** registered perturbations + `CLEAN` (**221** pairs, **676,260** predictions, **0** failed conditions).
- **3** active models were blocked at pre-sweep gates per governance rules (`DL02` & `RF05`: `BLOCKED_ARTIFACT_MISSING`; `FM04` TabDPT: `BLOCKED_CLEAN_PARITY` with `51.74 µm` max drift).
- **Rank Inversion Under Corruption:** `FM03` TabICLv2 (`14.37 µm` clean) and `ML01` Extra Trees (`14.41 µm` clean) lead on clean inputs, but **`DL04` TabR** (`23.95 µm` clean -> **`36.92 µm` mean corrupted MAE**, `+54.16%`) achieves the lowest mean corrupted MAE across the 16 perturbations, followed closely by `ML05` (`39.46 µm`), `ML02` (`39.52 µm`), `ML04` (`39.74 µm`), and `ML01` (`39.75 µm`).

## 2. Full-Sweep Aggregate Leaderboard (Raw MAE, n=3,060)

| Rank | ID | Model | Source | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst MAE (µm) | Mean ΔMAE (µm) | Mean Rel Deg (%) |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | `DL04` | TabR | M04A | 23.9516 | 36.9227 | 112.3780 (`P10_contrast_06`) | +12.9711 | +54.16% |
| 2 | `ML05` | LightGBM | M05C | 14.6393 | 39.4564 | 141.6211 (`P10_contrast_06`) | +24.8171 | +169.52% |
| 3 | `ML02` | Random Forest | M05C | 14.5027 | 39.5207 | 136.9169 (`P10_contrast_06`) | +25.0180 | +172.51% |
| 4 | `ML04` | XGBoost | M05C | 14.7391 | 39.7357 | 140.4070 (`P10_contrast_06`) | +24.9967 | +169.59% |
| 5 | `ML01` | Extra Trees | M05C | 14.4145 | 39.7533 | 136.1578 (`P10_contrast_06`) | +25.3388 | +175.79% |
| 6 | `DL05` | TabM | M04A | 23.5185 | 40.3153 | 117.2626 (`P10_contrast_06`) | +16.7968 | +71.42% |
| 7 | `ML06` | CatBoost | M05C | 15.0955 | 41.2856 | 136.4593 (`P10_contrast_06`) | +26.1901 | +173.50% |
| 8 | `FM03` | TabICLv2 | M05C | 14.3711 | 41.8008 | 130.9655 (`P10_contrast_06`) | +27.4297 | +190.87% |
| 9 | `DL03` | RealMLP | M05C | 15.9708 | 41.8481 | 140.6567 (`P10_contrast_06`) | +25.8773 | +162.03% |
| 10 | `SG04` | LITETime Regression | M04A | 27.7206 | 55.0452 | 103.4394 (`P10_contrast_06`) | +27.3246 | +98.57% |
| 11 | `SG06` | MultiROCKET-HYDRA Regression | M05C | 22.3345 | 55.9962 | 180.1523 (`P06_gnoise_10`) | +33.6617 | +150.72% |
| 12 | `RF02` | Linear Regression | M05C | 52.4496 | 70.8386 | 190.5997 (`P14_impulse_002`) | +18.3889 | +35.06% |
| 13 | `RF01` | Dummy Mean | M05C | 120.2711 | 120.2711 | 120.2711 (`P01_bright_m20`) | +0.0000 | +0.00% |

## 3. Historical Clean References (Clean-Only, Non-Corrupted)

| Reference ID | Status | Clean MAE (µm) | Clean RMSE (µm) | Lin's CCC |
|---|---|---:|---:|---:|
| `RF04_HISTORICAL_DLMwidth` | `HISTORICAL_CLEAN_REFERENCE` | 14.5927 | 27.1424 | 0.9820 |
| `RF03_HISTORICAL_AEDwidth` | `HISTORICAL_CLEAN_REFERENCE` | 33.2130 | 52.1882 | 0.9288 |
