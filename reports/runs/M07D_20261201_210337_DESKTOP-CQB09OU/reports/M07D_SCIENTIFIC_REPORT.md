# M07D Scientific Report — Controlled Augmentation Attribution

- **Run ID:** `M07D_20261201_210337_DESKTOP-CQB09OU`
- **Eligible Scope:** `7` new variants (`21 / 21` grouped fits accepted via 16-point gate, `357` evals, `1,453,704` rows, `3,724.84 s` / `21,600.0 s`); `DL03__RP05__AU04_UM01` blocked (`BLOCKED_UPDATE_COUNT_MISMATCH`: `8,890 != 8,820` updates/fold & `coslog4`/`flat_cos` schedule confounding).
- **Key Attribution Conclusions:**
  1. **Clean Duplication (`CD01 - AU00`):** Negligible or negative effect on robustness (`-0.48` to `+2.07 µm` corrupted MAE).
  2. **Augmentation Diversity (`AU04 - CD01`):** Drives essentially the entire robustness gain (`-13.62` to `-16.50 µm` corrupted MAE; `-95.59` to `-106.66 µm` worst-condition MAE) alongside the clean (`+3.98` to `+6.88 µm`) and zero-width (`+6.18` to `+11.40 µm`) trade-offs.
  3. **Update-Matched Augmentation (`AU04_UM01 - AU00`, `6,400 == 6,400` updates):** `HY03_SINGLE_RAW__AU04_UM01` (50 epochs) achieves `20.4119 µm` clean / `24.3435 µm` mean corrupted MAE (`-16.8387 µm` vs `AU00`) and enters Global Pareto Frontier C!
