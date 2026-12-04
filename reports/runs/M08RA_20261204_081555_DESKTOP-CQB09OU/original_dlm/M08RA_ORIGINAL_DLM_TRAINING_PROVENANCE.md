# Original DLM Training Provenance

- **Status:** `TRAINING_OVERLAP_DOCUMENTED` and `STORED_OUTPUT_ARTIFACT_LINKAGE_UNRESOLVED`.
- **Evidence (`Jakubowski & Tomczak 2024`, p. 6–7; `Scientific Data 2025`, p. 5):** The original DLM was trained and tested on the 19,098-observation `krkCMd` dataset (including 80/20 and 5-fold splits).
- **Implication:** Stored `DLMwidth` in `krkCMd_table.csv` cannot be treated as leakage-free grouped out-of-fold predictions.
