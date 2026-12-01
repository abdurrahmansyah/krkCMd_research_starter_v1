# M07B-R Pipeline Order Verification

- **Source Inspection (`src/evaluation/m07b_worker.py` & `M07B_PIPELINE_ORDER_AUDIT.json`):**
  - Training order: `X_expanded` (clean originals + 1 augmented copy per row) -> `apply_representation(X_expanded, rep_code)` (`RP00`: 501 dims, `RP02`: 501 dims, `RP05`: 1,002 dims `[RP00, RP02]`) -> model-native preprocessing (`StandardScaler` for `DL03`, none for `ML01`/`ML05`) -> estimator `fit()`.
  - Evaluation order: Canonical M07A held-out `X` -> `apply_representation(X, rep_code)` -> fitted preprocessing + estimator -> raw predictions -> separate nonnegative clipping.
- **Distinction:** Source-level contract and central preparation `M07B_PIPELINE_ORDER_AUDIT.json` are verified; worker-level intermediate tensor dumps were not persisted during Run 18.
