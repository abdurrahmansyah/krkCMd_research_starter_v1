# M07B-R Evaluation Row-Alignment Audit Report

- **Historical Risk:** `run_m07b_score_and_pareto.py` / `m07b_worker.py` used `if eval_ids_ref is None: eval_ids_ref = ev_ids` without asserting exact array equality across subsequent conditions (`P01–P16`).
- **Independent Audit Result (`51` matrices = `3` folds x `17` conditions):**
  - `all_hashes_match`: `True` (`51 / 51` exact SHA-256 matches against `M07A_CORRUPTION_FINGERPRINTS.json`).
  - `all_row_orders_exact_match_clean`: `True` (`np.array_equal(P_k_ids, CLEAN_ids)` is `True` for every `P01–P16` in Folds `0, 1, 2`).
- **Conclusion:** Potential implementation weakness is **resolved** with **zero actual row misalignment** in stored evaluation matrices. Historical worker consumption is inferred from `worker_result.json` + OOF prediction `source_row_id` alignment.
