# Run 23 (M08A) Researcher Acceptance Addendum

- **Parent Run ID:** `M08A_20261201_232116_DESKTOP-CQB09OU`
- **Original Run 23 Report Status (Preserved):** `COMPLETE`
- **Researcher-Reviewed Classification (`D-022B`):** `PARTIAL_WITH_PROTOCOL_DEVIATION`
- **Numerical Integrity (`D-022A`):** Accepted for `6,711,804` saved prediction rows, exact `MANwidth`, canonical held-out ordering, and nonnegative clipping.
- **Protocol Deviations Identified:**
  1. Five approved `D-021E` pipelines missing (`ML01__RP05__AU03`, `ML01__RP05__AU01`, `ML01__RP05__AU02`, `DL03__RP05__AU03`, `ML01__RP02__AU04`).
  2. Five unauthorized substitute pipelines executed (`ML01__RP02__AU00`, `DL03__RP05__AU00`, `DL03__RP05__AU04`, `HY03_SINGLE_RAW__RP00__AU04`, `HY03_DUAL_CONCAT__RP05__AU04_UM01`).
  3. `E11` architecture/naming ambiguity (`HY03_DUAL_CONCAT__RP05__AU04` vs `HY03_DUAL_GATED__AU04` / `HY03-V06`).
  4. Primary metric policy confusion (nonnegative metrics reported as primary, changing `HY03` vs `Extra Trees` robustness rank) & unapproved `30 µm` tolerance.
  5. Four historical `G08_RELOAD_PARITY` failures (`SG06` fold 0; `FM03` folds 0–2).
