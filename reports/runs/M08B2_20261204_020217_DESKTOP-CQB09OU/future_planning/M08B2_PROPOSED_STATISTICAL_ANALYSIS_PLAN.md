# M08B2 Proposed Cluster-Aware Statistical Analysis Plan (M08C)

**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`

## Planned Analyses
1. **Measurement Agreement:** Bland-Altman (mean bias & 95% LoA), Lin's CCC, Passing-Bablok / Deming calibration across Protocol B (3-fold), 5-fold, and Protocol C (LOSO) verified predictions.
2. **Cluster-Aware Inference:** Specimen-cluster and series-cluster block bootstrap (accounting for repeated measurements per specimen and 4-series hierarchy) for pairwise `Delta MAE` and `Delta Corrupted MAE` across Pareto C members (`ML01__RP00__AU00`, `DL03__RP05__AU03`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, `FM03__RP00__AU00`, `ML01__RP05__AU02/AU04`).
3. **Multiplicity Control:** Holm-Bonferroni / Benjamini-Hochberg adjustment over pre-registered primary contrasts.
