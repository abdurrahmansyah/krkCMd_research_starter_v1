# M08A-R Resource Comparability Limitations

- System-level `peak_vram_delta_mib` from `nvidia-smi` polling may read `0.0` for short GPU bursts, whereas `peak_cuda_alloc_mb` from PyTorch records exact CUDA allocator peak.
