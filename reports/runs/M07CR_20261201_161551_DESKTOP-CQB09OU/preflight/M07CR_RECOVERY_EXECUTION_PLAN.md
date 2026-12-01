# M07C-R Recovery Execution Plan

1. Implement `HY03_v1.1_DeterministicEquivalentPooling` (`250x8` matmul).
2. Verify CPU float64 & CUDA FP32 forward/gradient equivalence.
3. Run bounded synthetic readiness & representative DataLoader-backed CUDA profiling.
4. If all critical gates pass, execute 18 grouped fits & 306 evals.
