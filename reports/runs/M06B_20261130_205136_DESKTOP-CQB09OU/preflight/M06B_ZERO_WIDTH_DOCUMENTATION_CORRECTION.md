# M06B Zero-Width Documentation Correction (`D-014G`)

- **Original M06 Handoff Statement:** Reported `770` zero-width and `2,290` positive-width validation observations.
- **Verified Corrected Statement:** Actual Protocol A validation (`n=3,060`) contains **`796`** zero-width (`MANwidth == 0`) and **`2264`** positive-width (`MANwidth > 0`) observations.
- **Supporting Sources:** `M06_VALIDATION_MANIFEST.csv` (`796`), `M06_CONSOLIDATED_ROBUSTNESS_PREDICTIONS.csv.gz` (`796`), and `M06_ZERO_WIDTH_ROBUSTNESS.csv` (`n_zero_rows = 796`).
- **Scientific Metric Impact:** **None (documentation-only error)** — all M06 computed metric tables (`M06_ZERO_WIDTH_ROBUSTNESS.csv`, `M06_SUBGROUP_METRICS.csv`) already used the exact `796` / `2,264` counts; only the Run 15 prose handoff & Figure 9 title carried `n=770`.
