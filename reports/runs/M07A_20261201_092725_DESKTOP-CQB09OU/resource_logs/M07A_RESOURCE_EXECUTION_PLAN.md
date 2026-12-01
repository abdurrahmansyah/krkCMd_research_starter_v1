# M07A Resource & Execution Plan

- Scope: `4` models (`ML01`, `ML05`, `ML06`, `DL03`) × `6` representations (`RP00`–`RP05`) × `3` folds = `72` fitting procedures (`1,224` fold-condition evaluations).
- Timeouts: `600s` per fold-variant (`ML01`, `ML05`, `ML06`), `900s` per fold-variant (`DL03` on `cuda:0`).
