# Run 26 (`M08A-F`) `FM-D06` Historical Failure Erratum (`D-026D`)

- **Correction:** `FM-D06` was an **authorized** Run 26 synthetic AMP-disabled diagnostic.
- **Actual Recorded Failure:** `GPU_VRAM_BUDGET_EXCEEDED` (~`22,678.0 MiB` vs `19,545.8 MiB` watchdog allowance), not an unauthorized diagnostic and not an established CUDA OOM exception.
- **Distinction:** Authorized Run 26 synthetic AMP-disabled diagnostic vs prohibited Run 27/Run 28 scientific AMP-disabled execution.
