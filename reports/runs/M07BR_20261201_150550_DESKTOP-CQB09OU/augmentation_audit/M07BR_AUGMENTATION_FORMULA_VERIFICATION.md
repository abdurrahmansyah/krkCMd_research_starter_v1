# M07B-R Augmentation Formula & Parameter Verification

- **RNG Contract Verified (`M07B_AUGMENTATION_RNG_CONTRACT.yaml`):** `numpy.random.Generator(PCG64(SeedSequence([42, 70018, fold_id, policy_idx, component_idx])))`.
- **Parameter Bounds Verified (`M07B_AUGMENTATION_DIAGNOSTICS.csv`):** All `12` fold-policy populations (`97,728` augmented copies) show parameters strictly inside approved bounds (`b in [-40, 40]`, `a in [0.6, 1.4]`, `sigma in [0, 10]`).
- **Limitation (Read-Only Policy):** Exact Gaussian-noise (`z`) realizations were not stored separately in the `.npz` files; therefore exact noise-matrix reproduction is classified as `NOT_PERFORMED_READ_ONLY_AUDIT` (no regeneration permitted). Saved output arrays match all `12` historical `aug_sha256` hashes and `[0.0, 255.0]` bounds.
