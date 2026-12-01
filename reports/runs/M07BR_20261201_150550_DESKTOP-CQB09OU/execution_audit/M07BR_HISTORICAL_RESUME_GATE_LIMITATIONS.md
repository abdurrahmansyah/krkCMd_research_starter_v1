# M07B-R Historical Resume-Gate Limitations

- **Observed Code (`scripts/run_m07b_experiment.py`, line 59):** `if wres_path.exists():` skips execution and records `RESUME_COMPLETE` without verifying `worker_status == "PASS"`, artifact hash, reload status, or 17-condition prediction completeness.
- **Classification:** `POTENTIAL_IMPLEMENTATION_WEAKNESS` (not a confirmed historical deviation in M07B: `0 / 51` attempts used `RESUME_COMPLETE`; all `51` attempts ran fresh with `exit_code = 0`).
- **Future Requirement (`M07C_PROPOSED_SCIENTIFIC_ACCEPTANCE_GATE.md`):** Require 16-point acceptance verification before skipping any unit of work.
