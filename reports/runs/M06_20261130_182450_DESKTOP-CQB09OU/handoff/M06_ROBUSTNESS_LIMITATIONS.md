# M06 Methodological & Statistical Limitations

1. **Exploratory Protocol A Validation:** Results use historical Protocol A validation (`n=3,060`), previously used in model screening/tuning; not untouched final testing.
2. **Synthetic Stress Tests:** Perturbations (`P01`–`P16`) are profile-domain mathematical stress tests, not calibrated physical camera/scanner degradations.
3. **Unweighted 16-Condition Mean:** Perturbation families have unequal condition counts (e.g., 4 brightness vs 1 smoothing), so the unweighted mean weights families unevenly.
4. **Training-Membership Difference:** `DL04`, `DL05`, and `SG04` retain M04A early-stopping weights (`~80%` inner train), whereas M05C models used `100%` Protocol A train (`12,216` rows).
5. **Clustered Observations:** Observations are clustered by `Series + Image + Gridline` (6 stages per gridline); no inferential hypothesis tests were executed in M06.
