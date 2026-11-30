# M05 Search Space Validation Report

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Source Proposal:** `M05_PROPOSED_SEARCH_SPACES.yaml` (from `M04B_20261127_164911_DESKTOP-CQB09OU`)
- **Validation Status:** **PASS** (Frozen in `M05_FROZEN_SEARCH_SPACES.yaml`)

## Key Constructor & Constraint Verifications
1. **`ML01` ExtraTreesRegressor (`.venv`, max 15 trials):** `n_estimators`, `max_features`, `min_samples_leaf`, `max_depth` verified; `n_jobs=16`, `random_state=42` preserved.
2. **`ML02` RandomForestRegressor (`.venv`, max 10 trials):** `n_estimators`, `max_features`, `min_samples_leaf` verified; `bootstrap=True` (sklearn default) preserved.
3. **`ML04` XGBRegressor (`.venv-boost`, max 15 trials):** `n_estimators`, `max_depth`, `learning_rate`, `subsample`, `colsample_bytree`, `reg_lambda` verified; `tree_method="hist"`, `device="cpu"` preserved.
4. **`ML05` LGBMRegressor (`.venv-boost`, max 15 trials):** Conditional dependency `subsample_freq=1` fixed whenever `subsample < 1.0` so bagging is active.
5. **`ML06` CatBoostRegressor (`.venv-boost`, max 15 trials):** `iterations`, `depth`, `learning_rate`, `l2_leaf_reg` verified; `task_type="CPU"`, `allow_writing_files=false`.
6. **`DL02` FTTransformer (`.venv-deep`, max 8 trials):** `d_block` choices `[64, 96, 128]` are all divisible by `attention_n_heads=4`. D-011C group-aware early stopping + full-fold refit supported.
7. **`DL03` RealMLP_TD_Regressor (`.venv-deep`, max 10 trials):** `pytabkit` `fit()` accepts `val_idxs` or `val_fraction=0.0, use_early_stopping=False`. Uses full-fold fixed-epoch schedule (`n_epochs` tuned directly) to avoid internal random row-wise splitting.
8. **`FM03` TabICLRegressor (`.venv-foundation`, max 3 trials):** `tabicl==2.2.0` `__init__` verified (`n_estimators` in `[4, 8, 16]`, `offload_mode="cpu"`, `batch_size=1`, `use_fa3=False`). Zero weight fine-tuning.
9. **`SG06` MultiRocketHydraRegressor (`.venv-signal-hydra`, max 4 trials):** `aeon==1.6.0` verified (`n_kernels` in `[4, 8]`, `n_groups` in `[32, 64]`, `n_jobs=16`).
