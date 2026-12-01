# M06B `DL04` TabR Training & Retrieval Membership Reconciliation

- **Authorized Protocol A `train` total:** `12216` rows (`2,036` gridline groups)
- **Actual `DL04` Inner-Training & Retrieval DB Membership (`train_inner_mask == True`):** **`9774`** rows (verified identically in `m04a_data.py`, `M04A_DL04_scientific_v1_s42/worker_result.json`, and `m06_train_context_only.npz` `X_tr_in`)
- **Early-Stopping Inner-Validation Membership:** **`2442`** rows (`12,216 - 9,774 = 2,442` rows)
- **Resolution:** Run 15 handoff prose (`9,772`) was a typo/rounding estimate; the actual executed M04A training & M06 retrieval database membership was **`9,774`** rows with **`0`** validation/test overlap (`val_rows_overlap = 0`).
