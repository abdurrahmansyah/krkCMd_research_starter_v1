# Hyperparameter optimization and model configuration audit

## Purpose, design and choice rule

Researcher decisions D-011A–J, D-012A–F and D-013A authorize optimization of suitable cross-family candidates under a balanced, capped development procedure. The objective was pooled out-of-fold raw MAE in µm, with lower raw RMSE and higher Lin's CCC as tie-breaks. Nonnegative predictions were recorded separately. The matched scientific_v1 baseline was included per model to measure improvement and allow baseline retention.

Historical Protocol A training alone supplies 12,216 rows in three Series + Image grouped folds. Held-out memberships are 4,056/4,074/4,086 rows and 12/11/13 image groups. Protocol A validation (3,060) and test (3,822) were excluded from optimization. The rule for supported neural estimators selects epochs with a group-aware early-stopping split and reinitializes for full fitting. RealMLP uses the approved fixed-epoch procedure with use_early_stopping=False and val_fraction=0.0. Source: docs/DECISIONS.md, docs/EXPERIMENT_LOG.md, and reports/runs/M05_20261127_212657_DESKTOP-CQB09OU/splits/M05_INNER_CV_SUMMARY.csv.

The continuation ran isolated .venv-hpo with Optuna 5.1.0 and PyYAML 6.0.4. Eight persistent SQLite studies used TPESampler(seed=42, n_startup_trials=3), NopPruner and no automatic scientific retries. Their eight valid baselines were imported. FM03 used discrete TabICLv2 inference ensemble-size optimization in the original M05, outside the eight TPE studies. The foundation checkpoint remained frozen. Sources: scripts/run_m05c_tpe_controller.py, reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/studies/M05C_STUDY_INITIALIZATION.json and preflight/requirements_hpo_installed.freeze.txt.

## Slot and execution reconciliation

| ID | Authorized | M05 complete | M05C full executions | M05C reuse |
| --- | ---: | ---: | ---: | ---: |
| ML01 | 15 | 1 | 13 | 1 |
| ML02 | 10 | 1 | 9 | 0 |
| ML04 | 15 | 1 | 14 | 0 |
| ML05 | 15 | 1 | 14 | 0 |
| ML06 | 15 | 1 | 14 | 0 |
| DL02 | 8 | 1 | 7 | 0 |
| DL03 | 10 | 1 | 7 | 2 |
| FM03 | 3 | 3 | 0 | 0 |
| SG06 | 4 | 1 | 3 | 0 |
| Total | 95 | 11 | 81 | 3 |

The 95 authorized slots correspond to 92 completed evaluations and three duplicate/reused slots. In M05C, 84 newly registered TPE trials comprise 81 complete full executions and three reuse events. In the continuation budget ledger there are 243 successful fold worker receipts, exactly folds 0, 1 and 2 for each of the 81 executed trial IDs. The reused trial and its source with matching configuration SHA-256 are ML01_t12_optuna / ML01_t04_optuna, DL03_t03_optuna / DL03_t02_optuna and DL03_t05_optuna / DL03_t04_optuna. There are no scientific failures among the retained 95 slots. Eight initial Run 13 KeyError launches were exempt pre-fit technical failures and their time remained charged under D-012B. RF05 fold 2 recovery is a fixed-anchor event under D-012C. RF01, RF02 and RF05 are outside the 95-slot HPO budget.

The reconciliation uses reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/tables/M05C_CONSOLIDATED_TRIAL_HISTORY.csv, m05c_new_tpe_trials.json and M05C_CONTINUATION_BUDGET_LEDGER.jsonl in the same tables directory. Scientific worker time was 17,858.169 of 43,200 s, including the initial run charges.

## Baseline, selected configuration and freeze

Selected settings came from the accepted frozen configuration register. Models minimize pooled raw MAE on the same 12,216 inner held-out rows. Baseline and selected OOF MAEs are distinguished from a later single Protocol A validation upon refitting each fixed selection on the permitted training rows. No retuning used post-HPO validation results. M06 includes later fixed comparators that did not participate in M05 tuning. Historical AED and DLM validation rows are stored references.

| Model | Selection | scientific_v1 OOF MAE (µm) | selected OOF MAE (µm) | post-HPO validation (µm) |
| --- | --- | ---: | ---: | ---: |
| ML01 | ML01_t15_optuna | 14.6949751697637 | 14.684110608389517 | 14.414477470494237 |
| ML02 | ML02_t03_optuna | 14.740605656434187 | 14.612376548096806 | 14.502653566512643 |
| ML04 | ML04_t09_optuna | 15.063974254928361 | 14.844341366504564 | 14.739070796061496 |
| ML05 | ML05_t11_optuna | 15.503976406191212 | 14.87460684588666 | 14.639303494270994 |
| ML06 | ML06_t14_optuna | 15.478454419140958 | 15.142944962507219 | 15.09554688725849 |
| DL02 | DL02_t00_scientific_v1_r2 | 16.525105516627494 | 16.525105516627494 | 18.318091828867143 |
| DL03 | DL03_t04_optuna | 17.07953981918605 | 16.43299726204663 | 15.970788449734957 |
| FM03 | FM03_t02_nest16 | 14.75658159885494 | 14.702928620807906 | 14.37108205019159 |
| SG06 | SG06_t00_scientific_v1_r2 | 22.749119153871266 | 22.749119153871266 | 22.3345372484075 |
| RF01 | N/A | N/A | 116.79018733823071 | 120.27106501322332 |
| RF02 | N/A | N/A | 51.97886583521455 | 52.449628473331224 |
| RF05 | N/A | N/A | 32.576609420504354 | 23.866546892112012 |

Exact parameters, configuration fingerprints and versions are linked in [selected configurations](HPO_SELECTED_PARAMETERS.csv), the [search-space register](HPO_SEARCH_SPACE.csv) and the [software register](MODEL_SOFTWARE_VERSION_REGISTER.csv). The search-space CSV distinguishes approved domains and the realized controller's parameter representations, and records the discrete FM03 search. The selection register is reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/frozen_selection/M05C_CONFIGURATION_FREEZE.json. Effects of optimization are development comparisons conditional on the stated split and objective.
