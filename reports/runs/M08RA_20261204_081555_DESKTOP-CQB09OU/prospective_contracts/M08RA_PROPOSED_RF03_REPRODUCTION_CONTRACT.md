# Proposed RF03 Original AED Reproduction Contract

**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`

## Scope & Method
- **Implementation:** `RF03_AED_ORIGINAL_PORT_V1` (`src/reference/aed_original_port_v1.py`, faithful port of `CrackWidthAED_VBA.txt` with `k=6`, `resolution=6400 dpi`, `3.96875 µm/px`).
- **Stage 1:** One fixed-method clean reproduction pass on the exact `19,098` original profiles (preserving `Stage 0..5` `k=6` Gridline stack order).
- **Stage 2:** Reconcile reproduced `CLEAN` outputs against stored `AEDwidth` (reporting exact-equality rate, max/mean/median/quantile reproduction discrepancy `new_output - AEDwidth`).
- **Stage 3:** Conditional evaluation on the `16` frozen canonical corrupted conditions (`19,098 * 17 = 324,666` max unique predictions; reuse via matched `source_row_id` joins rather than redundant protocol reruns).
