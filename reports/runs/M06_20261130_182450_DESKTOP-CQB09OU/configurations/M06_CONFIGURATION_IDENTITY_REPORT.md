# M06 Configuration Identity & Fingerprint Reconciliation Report

## Canonical Serialization Specification
- Encoding: UTF-8 JSON (`json.dumps(canon, sort_keys=True, separators=(',', ':'), ensure_ascii=False)`)
- Key ordering: lexicographical ascending (`sort_keys=True`) across all nested dicts
- Numeric representation: finite IEEE-754 float (`-0.0` normalized to `0.0`), ints/bools preserved distinctly
- Metadata-only keys excluded from `semantic_config_sha256`: `timestamp`, `run_id`, `attempt_id`, `config_id`, `artifact_path`, `source_run_id`, `selected_trial_id`, `selection_status`, `config_sha256`

## Reconciliation Summary
- Total active M06 configurations audited: `16`
- Semantic matches: `16 / 16`
- All 6 M05C hash discrepancies (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL03`) are confirmed to be **raw file-formatting differences** (unsorted Optuna dump vs sorted YAML-reloaded refit dump) with **100% identical semantic configuration content**.
