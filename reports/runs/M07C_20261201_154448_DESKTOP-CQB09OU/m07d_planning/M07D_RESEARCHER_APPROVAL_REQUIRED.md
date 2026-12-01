# Researcher Decision Required to Unblock M07C

M07C stopped at Stage E (`BLOCKED_DETERMINISM`) per Section 25. To proceed, explicit researcher approval is needed for ONE of:
1. **Option A (Recommended):** Replace `AdaptiveAvgPool1d(8)` with deterministic fixed `AvgPool1d` (e.g. `AvgPool1d(kernel_size=31, stride=31)` on length `250` -> `8` bins) while keeping `torch.use_deterministic_algorithms(True, warn_only=False)` on CUDA.
2. **Option B:** Keep `AdaptiveAvgPool1d(8)` and approve `torch.use_deterministic_algorithms(True, warn_only=True)` for that CUDA op.
