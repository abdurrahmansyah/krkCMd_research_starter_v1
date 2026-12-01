# FM04 TabDPT Source & Parity Audit

- **Root Cause Found:** `TabDPTRegressor.fit()` computes `torch.pca_lowrank(train_x, q=128)` using randomized SVD from the global PyTorch RNG.
- Neither `M04B` (`m04a_scientific_worker.py`) nor `M06` (`m06_inference_worker.py`) seeded `torch.manual_seed(42)` before `est.fit()`, causing two fresh runs to sample different 128-D PCA projections (`unseeded_fit_max_abs_diff > 0` on synthetic data; `51.74 µm` on M06 vs M04B).
- Seeding `torch.manual_seed(42)` + `torch.cuda.manual_seed_all(42)` before `fit()` makes repeated runs bitwise identical (`seeded_fit_max_abs_diff = 0.0`), though M04B's original unseeded PCA projection matrix was not persisted.
