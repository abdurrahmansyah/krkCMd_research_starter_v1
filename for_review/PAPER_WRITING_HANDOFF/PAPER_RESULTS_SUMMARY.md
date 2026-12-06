# PAPER RESULTS SUMMARY (Full-Precision Anchors for Writing)

- **Primary 3-Fold CLEAN MAE Leader (`E01` Extra Trees Raw):** `14.799237 µm` (RMSE `32.087501`, CCC `0.973713`, MeanCorr `39.046250`, Worst `132.781638` on `P10_contrast_06`).
- **TabICLv2 Raw (`B09`):** CLEAN `14.958804 µm` (CCC `0.972808`), MeanCorr `41.685243 µm`, Clean Neg Rate `4.288%`.
- **Primary Mean Corrupted MAE Leader (`E05` ET Raw+SNV Contrast):** CLEAN `19.303845 µm`, MeanCorr `24.083936 µm` (`-38.32%` vs `E01`), Worst `34.217675 µm` (`P08_bright_m40`).
- **HY03 Single Raw (`E06`, 50ep, 63,169 params):** Raw CLEAN `18.940644 µm` (NN `18.531123`), Raw MeanCorr `24.451352 µm` (`-37.38%` vs `E01`; NN `24.005106`), Clean Neg Rate `9.195%`.
- **Worst-Condition Leader (`E10` ET SNV Mixed):** Worst `29.769831 µm` (`P11_gamma_07`), CLEAN `25.570629 µm`.
- **HY03 Dual Gated (`E11`, 100ep, 132,481 params):** Raw CLEAN `20.287094 µm`, MeanCorr `26.021285 µm`, Clean Neg Rate `8.833%`.
- **MultiROCKET-HYDRA (`B11` `SG06`):** Raw CLEAN `23.817407 µm`, Raw MeanCorr `50.593798 µm` (NN `48.666735`), Clean Neg Rate `11.111%`.
- **M08C Stratified Observation-Pooled Endpoints (`10,000` draws):**
  - `C1a`: `+4.1414` (`99.29%` `[2.7167, 5.6726]`)
  - `C1b`: `-14.5949` (`99.29%` `[-20.4747, -9.2579]`)
  - `C2`: `+0.2946` (`99.29%` `[-0.7401, 1.1292]`; LOSO reverses to `-0.6388 µm`)
  - `C3`: `-14.9623` (`99.29%` `[-20.5678, -9.7718]`)
  - `C4`: `-1.0027` (`99.29%` `[-2.8837, 1.3153]`)
  - `C5`: `-2.9109` (`99.29%` `[-4.4126, -1.7628]`)
  - `C6`: `+0.1596` (`99.29%` `[-0.3960, 0.7098]`)
