# M07A Representation Effect Analysis (RQ-M07A.1 to RQ-M07A.9)

- **RP01 (Mean Centering):** Reduces brightness-shift sensitivity (`-22%` to `-31%` corrupted MAE), leaving contrast scaling (`P10_contrast_06`) as the worst condition (`48.8–53.3 µm`).
- **RP02 (SNV):** Eliminates both unclipped additive brightness and positive contrast scaling (`P10_contrast_06` drops from `132–138 µm` to `<34 µm`), shifting worst condition to `P08_bright_m40` (saturation clipping).
- **RP03/RP04 (Derivatives):** Worsen both clean and corrupted MAE for tree/GBDT models (`ML01`, `ML05`, `ML06`), but `RP04` (smoothed derivative) improves `DL03` corrupted MAE (`-10.40%`) with modest clean trade-off (`+2.38 µm`).
- **RP05 (Raw+SNV):** Preserves clean accuracy (`<0.6 µm` loss) but clean-trained estimators rely on raw features, motivating M07B train-only augmentation.
