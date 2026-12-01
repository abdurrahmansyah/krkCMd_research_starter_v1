# M07C Planning Handoff — Controlled Hybrid & Custom Architecture Development

- **Recommended Anchors from M07B:**
  1. `ML05__RP05__AU04` (`20.96 µm` clean / `24.18 µm` corrupted / `31.23 µm` worst)
  2. `ML01__RP05__AU04` (`20.93 µm` clean / `24.27 µm` corrupted / `31.32 µm` worst)
  3. `ML01__RP05__AU02` (`19.77 µm` clean / `24.52 µm` corrupted / `35.30 µm` worst)
  4. `ML01__RP00__AU00` (`14.68 µm` clean / `38.97 µm` corrupted — clean accuracy anchor)
- **M07C Scope:** Evaluate whether lightweight multi-branch 1D-CNN / dual-stream (`RP00` + `RP02`) or gated residual hybrids trained with `AU04` can bridge the remaining `14.68 -> 20.93 µm` clean MAE gap while preserving `<= 24.2 µm` mean corrupted MAE on the same 3-fold `Series + Image` grouped inner CV.
