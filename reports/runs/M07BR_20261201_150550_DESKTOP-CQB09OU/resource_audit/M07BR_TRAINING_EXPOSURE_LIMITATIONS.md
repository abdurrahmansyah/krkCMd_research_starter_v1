# M07B-R Training Exposure Confounding & Limitations

- **Observation:** `AU01–AU04` double fitting rows per fold (`8,160 -> 16,320`, `8,142 -> 16,284`, `8,130 -> 16,260`) while preserving frozen hyperparameters and `DL03` fixed `140` epochs.
- **Derived Mathematical Estimate (`DL03` RealMLP, `batch_size=128`, `drop_last=False`, NOT directly measured from optimizer step logs):**
  - `AU00` (`~8,144` mean rows): `~64` batches/epoch x `140` epochs = `~8,960` optimizer updates.
  - `AU01–AU04` (`~16,288` mean rows): `~128` batches/epoch x `140` epochs = `~17,920` optimizer updates.
- **Confounding:** M07B evaluates the full augmentation pipeline and does not isolate augmentation diversity from 2x sample exposure or 2x optimizer updates. Clean-duplication (`Control A`) and update-matched (`Control B`) controls are proposed for M07D only.
