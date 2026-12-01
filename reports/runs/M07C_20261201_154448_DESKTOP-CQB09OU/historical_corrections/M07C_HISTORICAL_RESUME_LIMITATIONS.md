# M07C Historical Worker/Runner & Resume Limitations

- All `51 / 51` M07B `worker_result.json` files exist and report `COMPLETE`/`PASS` with `exit_code = 0`.
- `runner_status` in `M07B_SCIENTIFIC_ATTEMPT_LEDGER.csv` is `NaN` (`NOT_RECORDED`), so missing runner values are preserved as `NOT_RECORDED` rather than converted to `COMPLETE`.
- M07C enforces the 16-point atomic acceptance gate (`D-018I`) recording explicit `runner_status` and `watchdog_status`.
