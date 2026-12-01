# M07C Proposed Resource & Compute Plan

- **Ceiling:** `6` variants x `3` folds = `18` fitting procedures, `306` fold-condition evaluations, `1,246,032` max new predictions, `18` artifacts.
- **Derived Exposure Estimates (100 epochs, batch_size=128, drop_last=False):** `AU00` ~64 batches/epoch (~6,400 updates); `AU04` ~128 batches/epoch (~12,800 updates).
- **Workstation Policy:** Core i9-10900KF, 128 GiB RAM, Quadro RTX 6000 (24 GiB VRAM, sm_75); max worker RAM 64 GiB, max VRAM 20 GiB, 1 active worker, synthetic compatibility gate required before real fitting.
