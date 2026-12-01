# M07B-R Historical Resource Limitations

- **Recomputed from `M07B_RESOURCE_USAGE.csv` (`51` workers):**
  - Total worker `elapsed_sec`: `5787.986 s` (`96.47 min`)
  - Total `fit_sec`: `5463.306 s` (`91.06 min`)
  - Per-model worker `elapsed_sec`: `ML01 = 1712.751 s`, `ML05 = 286.548 s`, `DL03 = 3788.687 s`.
- **Recorded Limitations:** Process-tree peak RSS (`peak_rss_mb`) and GPU memory (`peak_cuda_alloc_mb`, `peak_gpu_used_mb`) are recorded per worker in `M07B_RESOURCE_USAGE.csv`, whereas separate inference-only time and continuous time-series monitor logs were `NOT_RECORDED`.
