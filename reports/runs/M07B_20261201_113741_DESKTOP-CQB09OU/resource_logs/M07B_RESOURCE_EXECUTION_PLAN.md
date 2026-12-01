# M07B Resource & Execution Plan

- Scope: `17` new variants × `3` folds = `51` fitting procedures (`867` fold-condition evaluations; max `3,530,424` new rows).
- Timeouts: `900s` per fold-variant (`ML01`, `ML05`), `1,200s` per fold-variant (`DL03` on `cuda:0`, 2x rows × 140 epochs).
