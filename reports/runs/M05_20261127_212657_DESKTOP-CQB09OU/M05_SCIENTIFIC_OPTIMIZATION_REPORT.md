# M05 Scientific Optimization Report (Partial — Optuna TPE Blocked Pending `.venv-hpo`)

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Status:** **PARTIAL / BLOCKED ON OPTUNA TPE**
  - **Stage A (Preflight & Inner CV Manifest):** `PASS` (`12,216` rows across 3 `Series + Image` folds: `4,056 / 4,074 / 4,086`, all `4` Series in every fold).
  - **Stage B (`scientific_v1` Inner CV Baselines):** `PASS` (`9 / 9` complete, `12,216` OOF predictions each).
  - **Stage C (`FM03` Discrete TabICLv2 Search):** `PASS` (`3 / 3` trials complete without Optuna: `n_estimators=16` achieved `14.7029 µm` vs `scientific_v1` `14.7566 µm`, `+0.36%` improvement).
  - **Stage C (Optuna TPE for `ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `SG06`):** **`BLOCKED`** — `optuna` is not installed in any of the 8 existing `.venv*` environments (`M05_OPTUNA_INSTALLATION_PROPOSAL.md`).
  - **Stage D (Fixed Anchors):** `PARTIAL` (`RF01` `116.7902 µm`, `RF02` `51.9789 µm` `COMPLETE`; `RF05` `FAILED` `Non-finite refit loss at epoch 1` on fold 2 under `D-011C` SGDM refit).
  - **Stages E, F, G (Freeze, Final Refit, Post-HPO Validation):** **`BLOCKED`** until Stage C TPE completes.
- **Budget Ledger:** `2,407.67 s` consumed out of `43,200.0 s` (`5.57%` used; `40,792.33 s` remaining). Zero historical validation (`3,060`) or test (`3,822`) exposure.
