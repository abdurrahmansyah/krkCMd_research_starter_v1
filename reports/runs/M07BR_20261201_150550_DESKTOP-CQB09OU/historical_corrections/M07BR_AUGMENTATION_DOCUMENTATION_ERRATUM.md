# M07B-R Augmentation Documentation Erratum

- **Original Report:** `reports\runs\M07B_20261201_113741_DESKTOP-CQB09OU\reports\M07B_SCIENTIFIC_REPORT.md` (SHA-256: `E6B70C85BD46B7BC89AC26D9A63A4C1A378567144727AECB0C0B9959E387648B`, preserved unchanged)
- **Classification:** `DOCUMENTATION_ERROR_CONFIRMED`
- **Affected Sentence (Section 1, Experimental Design):**
  - *Original erroneous text:* "`AU01` (Photometric), `AU02` (Structural/Blur+Downsample), `AU03` (Noise), `AU04` (Mixed Photometric+Structural+Noise)"
  - *Root Cause:* Authoring summary typo in `M07B_SCIENTIFIC_REPORT.md` conflated evaluation corruption families with training augmentation policies.
- **Verification from Execution Evidence (not source code alone):**
  1. `M07B_FROZEN_AUGMENTATION_REGISTER.yaml` defines `AU01` (brightness `[-40, 40]`), `AU02` (contrast `[0.6, 1.4]`), `AU03` (Gaussian noise `sigma in [0, 10]`), and `AU04` (mixed `contrast -> brightness -> noise -> single_clip`).
  2. `M07B_AUGMENTATION_GENERATION_MANIFEST.csv` records `12` matrices (`4` policies x `3` folds) matching `97,728` augmented copies.
  3. `M07B_AUGMENTATION_DIAGNOSTICS.csv` and `M07B_AUGMENTATION_FINGERPRINTS.json` (`3 entries`) confirm parameter draws strictly within `b in [-40, 40]`, `a in [0.6, 1.4]`, `sigma in [0, 10]`, with zero structural blur or downsampling in training augmentation.
  4. Gaussian smoothing and downsampling remain part of the **evaluation** corruption benchmark (`P07–P16`), not training augmentation.
