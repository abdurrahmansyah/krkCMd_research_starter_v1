# M07B-R Inherited AU00 Baseline Limitations Report

- **Historical Weak Gate:** `scripts/run_m07b_prepare_and_gates.py` marked `M07B_BASELINE_IDENTITY_VERIFICATION.json` as `VERIFIED_EXACT` using limited summary checks on `M07A_OOF_{ML01,ML05,DL03}.csv.gz`.
- **Independent M07B-R Component Audit:** Verified all `8` inherited pipelines (`24` M07A `.pkl` fold artifacts present and hashed as raw bytes; `24 / 24` M07A `SCIENTIFIC_ATTEMPT_LEDGER` entries `PASS`; `1,661,376` prediction rows preserved).
- **Remaining Limitation:** Internal fitted weights/states inside `.pkl` files are not deserialized under M07B-R read-only policy, so procedure-level identity is classified as `VERIFIED_WITH_DOCUMENTED_LIMITATION` rather than `VERIFIED_EXACT`.
