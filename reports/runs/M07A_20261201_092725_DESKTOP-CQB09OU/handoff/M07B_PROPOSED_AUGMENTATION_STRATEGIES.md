# M07B Proposed Train-Only Augmentation Strategies (Planning Only)

1. **Train-only bounded brightness/contrast/noise augmentation on `RP05` (Raw+SNV):** Force estimators to utilize the SNV branch when raw brightness/contrast shifts occur, aiming to retain `RP00` clean MAE (`~14.7–16.4 µm`) while approaching `RP02` corrupted MAE (`~26 µm`).
2. **Train-only saturation/noise augmentation on `RP02` / `DL03__RP04`:** Address residual `P08_bright_m40` clipping and noise sensitivity.
