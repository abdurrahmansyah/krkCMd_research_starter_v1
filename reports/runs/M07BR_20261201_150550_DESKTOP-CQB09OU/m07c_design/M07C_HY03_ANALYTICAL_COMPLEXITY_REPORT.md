# M07C HY03 Analytical Complexity Report (Not Runtime-Verified)

- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`
- **Analytical Parameter Counts (exact formula `C_out*(C_in*k + 1)` and `D_out*(D_in + 1)`):**
  - One stream branch: **`61,056`** (`64 + 128 + 256 + 15,424 + 12,352 + 32,832`)
  - Single-stream (`HY03-V01..V03`): **`63,169`** (`61,056 + 2,113`)
  - Dual-stream concatenation (`HY03-V04..V05`): **`126,273`** (`2 * 61,056 + 4,161`, ratio `1.999x` single-stream)
  - Dual-stream gated (`HY03-V06`): **`132,481`** (`2 * 61,056 + 8,256 + 2,113`, `+6,208` vs `V05`, ratio `2.097x` single-stream)
- **Discrepancy Note vs Prior Narrative Estimate:** Prior narrative listed `64,384 / 66,497 / 132,929 / 139,137`; independent analytical calculation yields **`61,056 / 63,169 / 126,273 / 132,481`** (difference of `3,328` per branch). Analytical values govern this specification.
