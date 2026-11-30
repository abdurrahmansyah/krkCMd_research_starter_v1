# M05 Strict Partition Access Policy (`Scope A / B / C`)

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Scope A (HPO & Inner CV):** Only the `12,216` historical Protocol A `train` rows (`M05_INNER_CV_MANIFEST.csv`) are permitted. Historical `validation` (`3,060` rows) and historical `test` (`3,822` rows) are strictly excluded from HPO workers (`test_rows_exposed_to_worker=0`, `val_rows_exposed_to_hpo_worker=0`).
- **Scope B (Configuration Freeze):** Uses completed inner CV OOF metrics only. Currently `BLOCKED` pending completion of Optuna TPE trials.
- **Scope C (Post-HPO Validation):** Strictly blocked until Scope B freeze is verified.
- **Historical Test (`3,822` rows):** Permanently sealed across all M05 scopes.
