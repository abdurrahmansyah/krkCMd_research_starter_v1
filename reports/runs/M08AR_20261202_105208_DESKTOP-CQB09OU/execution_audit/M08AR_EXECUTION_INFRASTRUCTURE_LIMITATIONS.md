# M08A-R Execution Infrastructure Limitations

- `m08a_acceptance.py` evaluated all 16 gates from disk/ledger evidence without hard-coded flags, but `G01_AUTHORIZATION` trusted `M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml` which deviated from `D-021E`.
- `run_m08a_controller.py` deleted `staged_predictions.csv.gz` on gate failure, so rejected predictions for `SG06` fold 0 and `FM03` folds 0–2 are not retained.
