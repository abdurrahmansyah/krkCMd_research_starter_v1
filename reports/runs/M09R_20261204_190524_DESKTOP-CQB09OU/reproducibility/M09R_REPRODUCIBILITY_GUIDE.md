# M09-R Portable Reproducibility Guide

- **Analysis Environment:** `.venv` (Python 3.11.9, kernel `krkcmd-research-newpc`).
- **Manuscript Environment:** `.venv-manuscript` (`python-docx`, `lxml`).
- **Included Recursive Source Dependencies:** `src/evaluation/m09_analysis.py`, `src/evaluation/m08c_cluster_statistics.py`, `src/evaluation/m08c_intervals.py`, and all imported `src.*` helpers.
- **Verification Terminology:** Distinguish `IDENTITY_VERIFIED` / `HASH_VERIFIED` / `INHERITED_ACCEPTED_RESULT` / `AGGREGATE_ARITHMETIC_RECONCILED` from `INDEPENDENTLY_RECOMPUTED`. Run 35 did not re-execute the full M09 13.2M-row prediction cycle or generate new bootstrap draws.
