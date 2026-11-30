# M05C Scientific Optimization Closure Report

- **Run ID:** `M05C_20261130_113526_DESKTOP-CQB09OU` (Parent: `M05_20261127_212657_DESKTOP-CQB09OU`)
- **Status:** **COMPLETE (`95 / 95` Scientific Trial Slots Accounted; `92` Complete OOF Trials + `3` Duplicate-Skipped; `3 / 3` Fixed Anchors Complete; `12 / 12` Post-HPO Validation Complete)**

## 1. D-012 Governance & Budget Closure
- **Optuna Environment:** `.venv-hpo` (`optuna==5.1.0`, `PyYAML==6.0.4`) isolated from all 8 validated model environments.
- **D-012B Reconciliation:** All 8 initial Run 13 `KeyError` launches (`load_inner_fold_arrays`) verified `PRE_FIT_TECHNICAL_FAILURE_EXEMPT`, leaving `84` additional TPE trials (`M05C_TECHNICAL_FAILURE_RECONCILIATION.csv`).
- **Cumulative HPO Budget (`M05C_CUMULATIVE_BUDGET_SUMMARY.csv`):** `2,407.667s` (Run 13) + `15,450.502s` (Run 14) = **`17,858.169s`** out of `43,200.0s` (**`41.34%`**, `25,341.831s` remaining).
- **RF05 Recovery (`D-012C`):** Controlled retry of `RF05` fold 2 **PASSED**, completing 3-fold OOF (`12,216` rows, `MAE=32.5766 µm`, `RMSE=50.8123 µm`, `CCC=0.9412`).

## 2. Matched Inner CV (`scientific_v1` vs Selected, `n=12,216` OOF)
- `ML05` LightGBM: `15.5040 -> 14.8746 µm` (`+4.06%`)
- `DL03` RealMLP: `17.0795 -> 16.4330 µm` (`+3.79%`)
- `ML06` CatBoost: `15.4785 -> 15.1429 µm` (`+2.17%`)
- `ML04` XGBoost: `15.0640 -> 14.8443 µm` (`+1.46%`)
- `ML02` Random Forest: `14.7406 -> 14.6124 µm` (`+0.87%`)
- `FM03` TabICLv2: `14.7566 -> 14.7029 µm` (`+0.36%`, `n_estimators=16`)
- `ML01` Extra Trees: `14.6950 -> 14.6841 µm` (`+0.07%`)
- `DL02` FT-Transformer: `16.5251 µm` (`BASELINE_SELECTED`)
- `SG06` MultiROCKET-HYDRA: `22.7491 µm` (`BASELINE_SELECTED`)

## 3. Post-HPO Validation Leaderboard (`n=3,060`, `36,720` Rows)
1. **`FM03` TabICLv2 (`n_estimators=16`):** **`14.3711 µm`** raw (`14.3572` clipped), `RMSE=29.1121`, `CCC=0.9795`, `R²=0.9601`
2. `ML01` Extra Trees (`ML01_t15_optuna`): `14.4145 µm` (`RMSE=29.8201`, `CCC=0.9784`)
3. `ML02` Random Forest (`ML02_t03_optuna`): `14.5027 µm` (`RMSE=29.9130`, `CCC=0.9782`)
4. `ML05` LightGBM (`ML05_t11_optuna`): `14.6393 µm` (`14.5925` clipped, `RMSE=29.3952`, `CCC=0.9790`)
5. `ML04` XGBoost (`ML04_t09_optuna`): `14.7391 µm` (`14.7038` clipped, `RMSE=30.4622`)
6. `ML06` CatBoost (`ML06_t14_optuna`): `15.0955 µm` (`15.0170` clipped, `RMSE=29.4585`)
7. `DL03` RealMLP (`DL03_t04_optuna`): `15.9708 µm` (`RMSE=31.4546`, `CCC=0.9761`)
8. `DL02` FT-Transformer (`BASELINE_SELECTED`, `D-011C` refit): `18.3181 µm` (`RMSE=33.8307`)
9. `SG06` MultiROCKET-HYDRA (`BASELINE_SELECTED`): `22.3345 µm` (`20.6125` clipped, `RMSE=33.4576`)
10. `RF05` DLM retrained (`FIXED_ANCHOR`, `D-011C` refit): `23.8665 µm` (`RMSE=39.1822`)
11. `RF02` Linear Regression (`FIXED_ANCHOR`): `52.4496 µm`
12. `RF01` Dummy Mean (`FIXED_ANCHOR`): `120.2711 µm`

**Historical References (`M05C_REFERENCE_VALIDATION_COMPARISON.csv`):** `DLMwidth` (`14.5927 µm`, `RMSE=27.1424`, `CCC=0.9820`) and `AEDwidth` (`33.2130 µm`, `RMSE=52.1882`, `CCC=0.9288`) remain separately labeled `HISTORICAL_REFERENCE`.
