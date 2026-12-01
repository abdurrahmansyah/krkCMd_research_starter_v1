# M06 Historical Resource Reporting Limitations

- `M06_RESOURCE_USAGE.csv` recorded `returncode=0`, `elapsed_sec`, `peak_rss_mb`, and `suspend_detected=False` for all 13 models; `runner_status` and `peak_gpu_used_mb` were blank (`NaN`) in the outer summary because `run_monitored_subprocess` keys differed from the outer CSV extractor, while CUDA allocated/reserved peaks were recorded inside per-condition `worker_result.json` (`M06B_HISTORICAL_RESOURCE_RECONCILIATION.csv`).
- Missing outer `peak_gpu_used_mb` values are preserved as `NOT_RECORDED` and never fabricated.
