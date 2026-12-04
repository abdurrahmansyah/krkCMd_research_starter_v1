# RF05 Architecture Reconciliation

- **Identity:** `RF05` is an **architecture-based PyTorch 1D-CNN retraining candidate** (`RF05DLMNormalizedAdapter` in `src/models/m02c_adapters.py` and `build_rf05_model` in `src/evaluation/m06b_neural_recovery.py`), **NOT** `RF04` (`krknet.mat`).
- **Comparison with Jakubowski & Tomczak (2024) Table 3:**
  - Original MATLAB: 15-layer `SeriesNetwork` (`ImageInputLayer 501x1x1` with `AverageImage` zero-center -> `Conv2d 4x1x64` -> BN -> ReLU -> `MaxPool 4x1 s=2` -> `Conv2d 16x1x32` -> BN -> ReLU -> `MaxPool 4x1 s=2` -> `Conv2d 32x1x32` -> BN -> ReLU -> `Dropout 0.2` -> `FC 1` -> `Regression MSE`).
  - PyTorch `RF05`: `Conv1d(1,64,4,padding='same')` -> `BN1d(64)` -> `ReLU` -> `MaxPool1d(4,stride=2)` -> `Conv1d(64,32,16,padding='same')` -> `BN1d(32)` -> `ReLU` -> `MaxPool1d(4,stride=2)` -> `Conv1d(32,32,32,padding='same')` -> `BN1d(32)` -> `ReLU` -> `Dropout(0.2)` -> `Flatten` -> `LazyLinear(1)`.
  - Classification: `ARCHITECTURE_BASED_REPRODUCTION` (not exact MATLAB binary/runtime parity).
