# M06B Neural Recovery Limitations

- PyTorch CUDA `Conv1d` / `BatchNorm1d` / multi-head attention backward kernels without `torch.use_deterministic_algorithms(True)` produce divergent training trajectories across separate runs even with identical `seed=42`, leading to `best_epoch=20` (vs M05C `17` for `DL02` and `2` for `RF05`).
