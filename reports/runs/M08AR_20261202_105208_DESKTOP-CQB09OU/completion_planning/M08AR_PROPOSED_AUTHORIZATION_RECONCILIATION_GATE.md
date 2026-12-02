# Proposed Pre-Execution Authorization Reconciliation Gate (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)

- Require exact 1-to-1 set equality on `(pipeline_id, model_id, representation, augmentation, epochs, config_sha256)` between researcher authorization and execution manifest before reserving any slot.
