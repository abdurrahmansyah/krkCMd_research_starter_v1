# M07C-R HY03 Scientific Report

- **Run ID:** `M07CR_20261201_161551_DESKTOP-CQB09OU`
- **Status:** `COMPLETE` (`18 / 18` grouped inner-CV fits accepted, `306 / 306` condition evals, `1,246,032` OOF prediction rows).
- **Primary Result:** All `6` `HY03_v1.1` variants completed cleanly under strict CUDA determinism (`max_mae_diff = 1.421e-14 µm`). However, **zero `HY03` variants outperform the strong conventional M07B baselines** (`ML05__RP05__AU04`: `20.96 / 24.18 µm`, `ML01__RP05__AU04`: `20.93 / 24.27 µm`, `ML01__RP00__AU00`: `14.68 / 38.97 µm`) on either Frontier B or Frontier C.
- **Controlled Comparisons (`HY03` internal):**
  - `AU04` strongly improves `HY03` corrupted MAE (`V02 vs V01`: `-14.43 µm`; `V05 vs V04`: `-14.85 µm`) with clean MAE trade-offs (`+5.06 µm`, `+6.14 µm`).
  - `HY03-V06` (Dual Gated) improves clean MAE over `V05` (`-2.02 µm`, `21.28 vs 23.30 µm`) at nearly identical mean corrupted MAE (`+0.33 µm`, `26.76 vs 26.43 µm`).
