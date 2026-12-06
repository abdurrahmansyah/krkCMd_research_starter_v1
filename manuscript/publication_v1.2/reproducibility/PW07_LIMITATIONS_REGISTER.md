# PW07 Complete Limitations Register

1. Single public dataset (`N=19,098`, 4 Series, 36 images); no external validation.
2. 1D spatial brightness profiles (`x1–x501`, 6,400 dpi); does not validate 2D field cameras.
3. Frozen synthetic perturbations (`P01–P16`) assuming label preservation, not physical re-imaging.
4. Overlapping CV training sets & dataset-level selection dependence.
5. Conditional fixed-prediction bootstrap specified post-descriptively (`99.29%` Bonferroni CIs; no formal p-values or equivalence margins).
6. Partial 5-fold coverage (`FM03` Fold 0 `G08` failure `N=15,264`; `HY03` loader failures).
7. Historical Reference Track: `RF03` V2 reproduction failed (`295` mismatches); `RF04` stored only; `RF05` blocked.
8. Run 33/34 infrastructure partial qualifications & unavailable visual PDF rendering in current environment.
