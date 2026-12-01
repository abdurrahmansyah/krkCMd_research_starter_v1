# M07C-R Architecture Amendment Register

- **Identity:** `HY03_v1.1_DeterministicEquivalentPooling`
- **Amendment:** Replaced `nn.AdaptiveAvgPool1d(8)` with `FixedLengthAdaptiveAvgPool1d(250, 8)` (`torch.matmul(x, W)`, persistent `[250, 8]` FP32 buffer, `256` nonzeros of `1/32`). Trainable parameters unchanged (`61,056 / 63,169 / 126,273 / 132,481`).
