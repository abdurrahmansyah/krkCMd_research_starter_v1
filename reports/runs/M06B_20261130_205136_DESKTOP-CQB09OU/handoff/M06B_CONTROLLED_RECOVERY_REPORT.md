# M06B Controlled Recovery Report (M06B_20261130_205136_DESKTOP-CQB09OU)

## 1. Neural Persistence & Synthetic Gate
- `DL02` and `RF05` atomic `.pt` state_dict + preprocessing/target-scale persistence repaired (`src/evaluation/m06b_neural_recovery.py`) and passed synthetic round-trip gate (`max_pred_diff=0.0`, `max_tensor_diff=0.0`).

## 2. Controlled Recovery Outcomes (1 Attempt Each)
- **`DL02` FT-Transformer (`D-014B`):** Persisted `DL02_M06B_recovered_attempt_001.pt` (`best_epoch=20` vs M05C `17`; reload `0.0`), `recovered_mae=16.9424 µm` vs M05C `18.3181 µm`, `max_abs_diff=75.72 µm` (`3,023/3,060` outside `0.05 µm`) -> **`RECOVERED_PARITY_FAIL`**.
- **`RF05` DLM Retrained (`D-014C`):** Persisted `RF05_M06B_recovered_attempt_001.pt` (`best_epoch=20` vs M05C `2`; finite losses/grads; reload `0.0`), `recovered_mae=46.9649 µm` vs M05C `23.8665 µm`, `max_abs_diff=194.16 µm` (`3,058/3,060` outside `0.05 µm`) -> **`RECOVERED_PARITY_FAIL`**.
- **`FM04` TabDPT (`D-014E`):** Root cause proven (`TabDPTRegressor.fit()` calls `torch.pca_lowrank` with unseeded global PyTorch RNG; M04B did not persist `est.projection`). Seeded retry (`seed=42`) achieved `24.0424 µm` vs M04B `23.9026 µm`, `max_abs_diff=52.64 µm` (`3,049/3,060` outside `0.01 µm`) -> **`BLOCKED_CLEAN_PARITY`**.
