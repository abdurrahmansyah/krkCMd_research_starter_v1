# M08R-A Run 30 Synthetic Readiness Erratum (D-029D)

- **Recorded Jobs:** `8` synthetic readiness jobs (`5` PASS: `SR02, SR03, SR06, SR07, SR08`; `3` failures: `SR01, SR04, SR05`), cumulative `1,504.890` seconds.
- **Errata Recorded:**
  1. `SR01` & `SR04` initial `HY03` verifier failures (`sd_train` vs `std_train` schema mismatch).
  2. `SR05` (`SG06`) `600 s` synthetic timeout -> prospective feasibility deviation resolved under `1,800 s` scientific cap.
  3. `SR07` & `SR08` corrective `HY03` readiness reruns preserved with rerun provenance limitation.
  4. Actual `TargetStandardizer` schema: `mu_train`, `std_train`, `scale_train`, `ddof`, `epsilon`, `output_unit`, `target_dtype`.
