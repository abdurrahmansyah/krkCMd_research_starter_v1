# Proposed RF05 Grouped Scientific Procedure (Protocol B 3-Fold)

**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (`RF05_FUTURE_PROCEDURE_REQUIRES_RESEARCHER_DECISION`)

## Minimal Recommended Scope
- **Protocol:** Primary 3-fold `protocol_b_primary_grouped_3fold.csv` only (5-fold & LOSO deferred by default).
- **Architecture:** `RF05_DLM_RETRAIN_ADAPTER_V1` (15-layer 1D-CNN, `70,113` params, training-only scalar zero-center `X - mean_train`, target `y_um / 3.96875`, SGDM `lr=1e-3..1e-5`, `momentum=0.9`, `batch_size=128`).
- **Open Researcher Decision:** Fixed `50` epochs (`3` primary fits) vs grouped inner-monitor early stopping (additional monitor training stages must be counted explicitly).
- **Caps:** `1` pipeline definition, `3` primary fits, `51` fold-condition evaluations, `324,666` predictions.
