# M08C Statistical Scientific Report

- **Primary Resampling:** Series-stratified paired `Series+Image` cluster bootstrap (`10,000` draws, `seed=42`, `PCG64`, `0` invalid replicates).
- **Key Findings (Observation-Pooled):**
  - `C1a (E06-E01 CLEAN)`: `+4.1414 µm` (Marg 95% `[3.0787, 5.2714]`, Bonf `[2.7167, 5.6726]`, `ENTIRELY_ABOVE_ZERO`).
  - `C1b (E06-E01 Mean Corr)`: `-14.5949 µm` (Marg 95% `[-18.5755, -10.6339]`, Bonf `[-20.4747, -9.2579]`, `ENTIRELY_BELOW_ZERO`).
  - `C2 (E06-E07 Mean Corr)`: `+0.2946 µm` (Marg 95% `[-0.4347, 0.9418]`, Bonf `[-0.7401, 1.1292]`, `INCLUDES_ZERO`).
  - `C3 (E05-E01 Mean Corr)`: `-14.9623 µm` (Marg 95% `[-18.8227, -11.1195]`, Bonf `[-20.5678, -9.7718]`, `ENTIRELY_BELOW_ZERO`).
  - `C4 (E10-E07 Worst Cond)`: `-1.0027 µm` (Marg 95% `[-2.2957, 0.8071]`, Bonf `[-2.8837, 1.3153]`, `INCLUDES_ZERO`).
  - `C5 (E09-E01 Mean Corr ZW)`: `-2.9109 µm` (Marg 95% `[-3.9695, -1.9753]`, Bonf `[-4.4126, -1.7628]`, `ENTIRELY_BELOW_ZERO`).
  - `C6 (B09-E01 CLEAN)`: `+0.1596 µm` (Marg 95% `[-0.2452, 0.5541]`, Bonf `[-0.3960, 0.7098]`, `INCLUDES_ZERO`).
- **Limitations:** Conditional on fixed OOF predictions, frozen 16 corruptions, 4 Series, 36 image clusters, and post-selection endpoint specification. Zero formal p-values or hypothesis tests executed.
