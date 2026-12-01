# M07C-R Representative Resource Execution Plan

- **Device:** `cuda:0` (`Quadro RTX 6000`)
- **Profiling Method:** DataLoader-backed `batch_size=128` (`5` warmup + `30` measured updates) using `run_one_batch_step` + non-training overheads + `25%` headroom.
- **Projected Cumulative Time (18 folds):** `6634.9 s` vs `32,400.0 s` ceiling (`20.48%`).
