# Experiment Log

Append-only log. Do not rewrite old results.

## EXP-000 — Starter package created
- Date: 2026-11-20
- Status: NOT RUN
- Scope: Project scaffold, baseline notebook, environment instructions.
- Dataset status: user reports krkCMd_table.csv and krkCMd_scripts.zip downloaded; krkCMd_images.zip still downloading.
- Results: none. No model has been trained.
- Next: place CSV/scripts in data/raw, create environment, run notebook audit cells.

## EXP-001 — Schema correction and comprehensive dataset audit
- Date: 2026-11-23
- Status: COMPLETED
- Scope: Environment setup (Python 3.11.9, .venv, ipykernel), dataset schema audit on krkCMd_table.csv, script inspection on krkCMd_scripts.zip, and metadata column alignment.
- Dataset status:
  - 19,098 rows, 510 columns, 0 missing cells, 0 duplicate rows.
  - Column name correction: `Gridline` verified (template previously used `Grid`).
  - Feature count: exactly 501 features (`x1` to `x501`), all numeric in [0, 255].
  - Target: `MANwidth` verified (19,098 values, range [0.0, 813.59] um, mean 148.88 um).
  - Baselines: `DLMwidth` and `AEDwidth` present for comparison.
  - Grouping validation: `Series + Image + Gridline` yields exactly 3,183 unique physical groups, each with exactly 6 observations matching Stage 1 through 6.
- Scripts examined:
  - `CrackWidthDLM_Matlab.m` + `krknet.mat` (DLM 1D-CNN, 6400 dpi conversion: 3.96875 um/px).
  - `CrackWidthAED_VBA.txt` (AED analytical local extrema method).
  - `Crack_Multi_Intersection_ROI_ImagJ.txt` (ImageJ2 ROI extraction: 500 px length yielding 501 points).
- Results: No machine learning model was trained. Notebook safety guard halted before training due to `Grid` vs `Gridline` discrepancy. Schema corrected in code and config.
- Next: Run benchmark models (Ide 1) after user approval.

## EXP-002 — Milestone M01: Model Registry and Compatibility Assessment
- Date: 2026-11-25
- Status: COMPLETED (Exploratory / Compatibility Audit Only)
- Scope: Hardware & environment audit, 32-candidate model registry, dependency resolution analysis, synthetic profile L0/L1 smoke testing, DLM and AED reproduction feasibility study.
- Key Findings:
  - System: Windows 11, Intel Core i7 (14C/20T), 31.7 GB RAM, NVIDIA RTX 3050 Laptop (4GB VRAM), 37.5 GB free disk space.
  - MATLAB R2026b is installed, but Deep Learning Toolbox is absent.
  - 8 installed models passed synthetic 501-feature L0/L1 smoke tests (0 errors, 100% finite predictions).
  - 24 remaining models registered with primary citations, licenses, and environment isolation plans.
  - Feasibility of faithful Python port for AED confirmed. Table 3 of 2024 paper provides exact 15-layer architecture for DLM retrained.
- Results: Zero machine learning models were trained on actual krkCMd data. No baseline notebooks or manuscript results were altered.
- Next: Await user approval on environment plan and model selection before installing packages or executing L2 progressive capacity tests.

## EXP-003 — Milestone M01-R: New Workstation Migration, Clean Environment Rebuild & M00 Reproduction
- Date: 2026-11-25
- Run ID: `M01R_20261125_032229_DESKTOP-CQB09OU`
- Status: COMPLETED (Migration, Exact Baseline Rebuild, M00 Reproduction & Compatibility Reassessment; NO New Model Training)
- Host: `DESKTOP-CQB09OU` (Windows Pro 24H2 Build `26100.9711`, Intel Core i9-10900KF 20T, 127.92 GB RAM, 1,752.80 GB free C:, NVIDIA Quadro RTX 6000 24 GB VRAM, Driver 621.24 / CUDA UMD 13.5).
- Environment:
  - Installed official Python 3.11.9 (64-bit) with researcher approval; preserved copied `.venv` as `.venv_old_pc_backup`.
  - Rebuilt `.venv` with exact historical package versions (`numpy 2.4.6`, `pandas 2.3.3`, `scipy 1.17.1`, `scikit-learn 1.9.1`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `joblib 1.6.0`, `pyyaml 6.0.4`, `openpyxl 3.1.5`, `pypdf 7.1.1`, `ipykernel 6.31.0`, `nbconvert 7.17.2`, `nbclient 0.11.0`, `psutil 7.2.2`); `pip check` passed.
  - Registered Jupyter kernel `krkcmd-research-newpc` (`Python (krkCMd Research - New PC)`).
- Dataset & Split Verification:
  - `data/raw/krkCMd_table.csv` SHA-256 `CCCA7965B225F77D35567573BB557A6E0476122C381E14AB1BDA898DF9F9B909` (19,098 rows, 510 cols, 3,183 groups, Stage 1..6 complete).
  - Historical `group_split_manifest.csv` reproduced row-for-row and order-for-order identically (12,216 train / 3,060 val / 3,822 test; zero group overlap).
- M00 Reproduction (Isolated Workspace, `212.272s` total via `nbclient`):
  - `Dummy_mean`, `LinearRegression`, `HistGradientBoosting`, `SVR_RBF`: bitwise identical predictions across all 3,822 test rows (`max_abs_diff = 0.0`).
  - `ExtraTrees` (`max_abs_diff = 1.71e-13` µm) and `RandomForest` (`max_abs_diff = 2.27e-13` µm): numerical agreement within `< 3e-13` µm (MAE `14.311523` µm and `14.407363` µm; `ExtraTrees` 2.12x faster: `17.74s` vs `37.56s`; `RandomForest` 1.72x faster: `59.76s` vs `102.99s`).
  - Robustness & per-Series metrics reproduced within `< 6e-15` µm; `ExtraTrees` remains validation-selected model.
- M01 Reassessment:
  - All 32 candidates preserved; 8 installed baseline candidates passed synthetic L0/L1 smoke tests (`ML01-03`, `ML07`, `DL01` [sklearn], `RF01-02`, `RF03` [simplified AED prototype]); transitive `pip install --dry-run` resolved for all 6 proposed environments.
  - Known M01.1 issues documented separately without premature implementation.
- Next: Await researcher review of `reports/runs/M01R_20261125_032229_DESKTOP-CQB09OU/M01_R_MIGRATION_REPORT.md` and approval before proceeding to M01.1 or M02.

## EXP-004 — Milestone M02A: Boosting & CPU Signal Provisioning and Synthetic Capacity Assessment
- Date: 2026-11-25
- Run ID: `M02A_20261125_074616_DESKTOP-CQB09OU`
- Status: PARTIAL (4/5 candidates SCALE_CHECK_PASS through L2C; SG06 BLOCKED at L0 due to missing `torch` soft dependency in CPU-only env; ZERO real krkCMd training)
- Environments Created:
  - `.venv-boost` (Python 3.11.9, kernel `krkcmd-boost`): `xgboost==3.2.0`, `lightgbm==4.7.0`, `catboost==1.2.10`, `numpy==2.4.6`, `pandas==3.1.1`, `scikit-learn==1.9.1`; `pip check` clean; lock 100% matched.
  - `.venv-signal-cpu` (Python 3.11.9, kernel `krkcmd-signal-cpu`): `aeon==1.6.0`, `numba==0.63.1`, `llvmlite==0.46.0`, `numpy==2.3.5`, `pandas==3.0.6`, `scikit-learn==1.9.1`; `pip check` clean; lock 100% matched.
- Synthetic L0/L1/L2 Results (strictly synthetic `seed=42`, `D=501`, max `12,216` train / `3,822` test rows):
  - `ML04` (`XGBRegressor`), `ML05` (`LGBMRegressor`), `ML06` (`CatBoostRegressor`), `SG05` (`RocketRegressor`): PASS L0, L1 (incl. joblib reload parity), L2A, L2B, and L2C within dynamic RAM budget and 300s timeout.
  - `SG06` (`MultiRocketHydraRegressor`): FAILED/BLOCKED at L0 because `aeon 1.6.0` requires `torch` (soft dependency), which is prohibited in M02A; deferred to M02B without substituting `MultiRocketRegressor` or `HydraRegressor`.
- Baseline `.venv` and M00/M01/M01-R/M01.1 historical artifacts remain completely unchanged.
- Next: Await researcher review of `reports/runs/M02A_20261125_074616_DESKTOP-CQB09OU/M02A_PROVISIONING_REPORT.md` before M02B.

## EXP-005 — Milestone M02B: Deep Learning, GPU, Neural Signal & SG06 Provisioning
- Date: 2026-11-25
- Run ID: `M02B_20261125_081433_DESKTOP-CQB09OU`
- Status: PARTIAL (8/11 targets SCALE_CHECK_PASS through L2C; RF05 L0/L1 PASS / L2A FAILED non-finite SGDM loss; SG06 L0..L2B PASS / L2C 300s timeout; DL04 CONDITIONAL repo-only; ZERO real krkCMd training)
- GPU Verification (`Quadro RTX 6000`, Turing `sm_75`, `torch==2.9.1+cu128`): `GPU_PASS` (FP32 matmul + Conv1d + backward, FP16 AMP, and SDPA `math`/`mem_efficient` all finite).
- Environments Created:
  - `.venv-deep` (`krkcmd-deep`): `torch==2.9.1+cu128`, `rtdl-revisiting-models==0.0.2`, `rtdl-num-embeddings==0.0.12`, `tabm==0.0.3`, `pytabkit==1.8.0`, `delu==0.0.26`, `einops==0.8.2`, `numpy==2.4.6`; `pip check` clean; `nbclient` PASS.
  - `.venv-signal-tf` (`krkcmd-signal-tf`): `aeon==1.6.0`, `tensorflow==2.21.0`, `keras==3.15.1`, `numba==0.63.1`, `numpy==2.3.5`; `pip check` clean; `nbclient` PASS (`CPU_ONLY`).
  - `.venv-signal-hydra` (`krkcmd-signal-hydra`): `aeon==1.6.0`, `torch==2.9.1+cu128`, `numba==0.63.1`, `numpy==2.3.5`; `pip check` clean; `nbclient` PASS (`CPU`).
- Synthetic L0/L1/L2 Results (`seed=42`, `D=501`):
  - `DL01`, `DL02`, `DL03`, `DL05` (`k=8`), `SG01`: `SCALE_CHECK_PASS` on `cuda:0` through L2C (`12,216` -> `3,822`).
  - `SG02` (`ResNetRegressor`), `SG03` (`InceptionTimeRegressor`), `SG04` (`LITETimeRegressor`): `SCALE_CHECK_PASS` on `CPU_ONLY` through L2C.
  - `RF05` (`DLM15LayerCNN_Table3`, SGDM): L0/L1 `PASS` on `cuda:0`; L2A `FAILED` (`FloatingPointError: Non-finite training loss` on unnormalized `[0, 255]` inputs).
  - `SG06` (`MultiRocketHydraRegressor`): L0/L1/L2A/L2B (`15.73 GiB` RSS) `PASS` on `CPU`; L2C `FAILED` (`WALL_CLOCK_TIMEOUT (300s)` at `26.35 GiB` RSS).
  - `DL04` (`TabR`): `CONDITIONAL` (non-PyPI repo `yandex-research/tabular-dl-tabr` @ `17baa908`).
- Next: Await researcher review of `reports/runs/M02B_20261125_081433_DESKTOP-CQB09OU/M02B_PROVISIONING_REPORT.md` before M02C or any real data experiments.

## EXP-006 — Milestone M02C: Tabular Foundation Models & Deferred Candidate Recovery
- Date: 2026-11-25/26
- Run ID: `M02C_20261125_203053_DESKTOP-CQB09OU`
- Status: PARTIAL (Track B: DL04, RF05, SG06 all SCALE_CHECK_PASS through L2C; Track A: FM03 & FM04 PASS through L2B [4,096 rows] / FAILED L2C, FM01 & FM02 BLOCKED_LICENSE pending PriorLabs token; ZERO real krkCMd training)
- Environments Created:
  - `.venv-foundation` (`krkcmd-foundation`): `torch==2.9.1+cu128`, `tabpfn==10.2.0`, `tabicl==2.2.0`, `tabdpt==1.3.2`, `huggingface_hub`, `numpy==2.4.6`; `pip check` clean; `GPU_PASS` (`Quadro RTX 6000`, `matmul_finite=True`, `grads_finite=True`, `params_finite=True`).
  - `.venv-tabr` (`krkcmd-tabr`): `torch==2.9.1+cu128`, `faiss-cpu==1.16.0`, `delu==0.0.26`, `tomli-w==1.2.0`, `tensorboard==2.21.0`, `yandex-research/tabular-dl-tabr` @ `17baa908`.
- Results (strictly synthetic `seed=42`, `D=501`):
  - `DL04` (`bin.tabr.Model`, CPU `faiss-cpu`): L0..L2C `PASS` (`861.95 MiB` RSS, `52.11 s` wall).
  - `RF05` (`DLM15LayerCNN_Table3_Normalized`, train-only zero-center + `pi2mi=3.96875`, `cuda:0`): L0..L2C `PASS` (`1,131.49 MiB` RSS, `111.15 MiB` VRAM, `9.59 s` wall).
  - `SG06` (`MultiRocketHydraRegressor`, `.venv-signal-hydra`, CPU `n_jobs=16`, `1,800s` cap): L2C `PASS` (`344.86 s`, `26,234.87 MiB` RSS).
  - `FM03` (`TabICLv2`, `batch_size=1`, `cuda:0`) & `FM04` (`TabDPT`, `batch_size=128`, `cuda:0`): L0..L2B `PASS` (`8.31 GiB` & `8.16 GiB` VRAM); L2C `FAILED` (VRAM reserve / timeout).
  - `FM01` (`TabPFN-3.5`) & `FM02` (`TabPFN-3.5-Fast`): L0 `PASS`; L1 `BLOCKED_LICENSE` (`TabPFNLicenseError` — requires researcher acceptance at `https://ux.priorlabs.ai`).
- Next: Await researcher review of `reports/runs/M02C_20261125_203053_DESKTOP-CQB09OU/M02C_PROVISIONING_REPORT.md` before M03.

## EXP-007 — Milestone M03: Scientific Evaluation Protocol, Foundation Readiness Closure & Reference Benchmark Planning
- Date: 2026-11-26
- Run ID: `M03_20261126_132016_DESKTOP-CQB09OU`
- Status: COMPLETE (PROPOSED PROTOCOL; ZERO real `krkCMd` training; ZERO `.venv*` modifications; 0/32 `APPROVED`)
- Foundation Readiness Closure (strictly synthetic `seed=42`, `D=501` in `.venv-foundation`):
  - `FM03` (`TabICLRegressor`, `offload_mode="cpu"`, `batch_size=1`, `use_fa3=False`): L1 `PASS` (`9.61 s`), full **L2C `PASS`** (`12,216 -> 3,822` in `52.719 s` wall, `18,418 MiB` peak CUDA res, `18,569 MiB` VRAM delta, `suspend_detected=false`).
  - `FM04` (`TabDPTRegressor`, `context_size=2048`, `n_ensembles=8`): L1 batch consistency `PASS` (`max_abs_diff=3.05e-05`), full **L2C `PASS`** (`12,216 -> 3,822` in `2,361.703 s` / ~39.4 min wall, `10,864 MiB` peak CUDA res, `suspend_detected=false`).
  - `FM01` (`TabPFN-3.5`) & `FM02` (`TabPFN-3.5-Fast`): remain `BLOCKED_LICENSE` (`TABPFN_TOKEN` not set).
- Readiness Reconciliation (32 candidates): `6` M00 historical + `17` additional synthetic L2C PASS (`23` M04-eligible) + `2` `BLOCKED_LICENSE` + `2` reference pending (`RF03`, `RF04`) + `5` custom `DESIGN_REQUIRED`; `0` `APPROVED`.
- Dataset Audit & Proposed Split Manifests (`data/processed/krkCMd_table.csv`: `19,098` rows, `3,183` gridline groups, `36` `Series + Image` groups, `4,900` exact zero-width observations):
  - Generated `protocol_b_series_image_3fold.csv`, `protocol_b_series_image_5fold.csv`, and `protocol_c_leave_one_series_out.csv` (`max_folds_per_image_group=1`).
- Infrastructure & Code Deliverables:
  - Repaired `scripts/resource_policy.py` (suspend/sleep gap detection, bounded `nvidia-smi` timeout, `clock_fn` injection) and documented M02C `48,477.078 s` anomaly in `WATCHDOG_ANOMALY_INVESTIGATION_M03.md`.
  - Implemented `src/evaluation/metrics.py`, `src/features/perturbations.py`, `src/evaluation/experiment_runner.py` (guarded against real-data training), and `tests/test_m03_metrics_perturbations_watchdog.py` (`37` unit tests `OK`).
- Next: Await researcher review and explicit approval of `reports/runs/M03_20261126_132016_DESKTOP-CQB09OU/M03_EVALUATION_PROTOCOL.md` and `M04_EXECUTION_PLAN.md` before M04.

## EXP-008 — Milestone M04A: First Scientific Model Screening on Actual krkCMd Data (Protocol A Train + Validation)
- Date: 2026-11-26
- Run ID: `M04A_20261126_145808_DESKTOP-CQB09OU`
- Status: PARTIAL (20/23 targeted candidates PASS; 3/23 FAILED 3,600s wall-clock cap [`SG02`, `SG03`, `FM04`]; 0 test-partition exposure; 0 `.venv*` modifications)
- Approved Governance: `D-009A` through `D-009J` (`docs/DECISIONS.md`); `seed=42`, `scientific_v1` prespecified configurations, zero HPO (`D-009G`).
- Top Validation Results (Raw MAE µm, `n=3,060`):
  - #1 `ML01` Extra Trees: `14.2536` (`RMSE=28.9352`, `CCC=0.9796`)
  - #2 `FM03` TabICLv2 (zero-shot): `14.3933` (`RMSE=29.1724`, `CCC=0.9794`)
  - #3 `ML02` Random Forest: `14.5582` (`RMSE=29.8717`, `CCC=0.9783`)
  - #4 `ML04` XGBoost: `14.7437`; #5 `ML06` CatBoost: `14.9827`; #6 `ML05` LightGBM: `14.9981`; #7 `ML03` HGB: `15.2379`
  - Neural/Signal/Ref: `DL03` (`16.6599`), `DL02` (`16.7273`), `RF05` (`17.4926`), `SG06` (`22.3345`), `DL05` (`23.5185`), `DL04` (`23.9516`), `DL01` (`24.2129`), `SG05` (`26.2482`), `SG04` (`27.7206`), `ML07` (`29.7191`), `SG01` (`41.8803`), `RF02` (`52.4496`), `RF01` (`120.2711`).
- Notebook & Verification: Executed `notebooks/01_M04A_scientific_screening_analysis.ipynb` via `krkcmd-research-newpc` (`01_M04A_scientific_screening_analysis_executed.ipynb` + `.html`); `41` unit tests `OK`; independent MAE/RMSE recomputation `max_diff=0.0`.
- Next: Stop after M04A and await researcher review of `for_review/result_run_11_M04A.md` and `M04A_review_package.zip`.

## EXP-009 — Milestone M04B: Scientific Screening Completion, Exploratory Statistical Analysis & Finalist Selection
- Date: 2026-11-27
- Run ID: `M04B_20261127_164911_DESKTOP-CQB09OU`
- Status: PASS (23/23 authorized candidates PASS; 70,380 validation predictions; exploratory paired image-cluster bootstrap B=10,000 complete; 0 test-partition exposure; 0 `.venv*` modifications)
- Approved Governance: `D-009A`–`D-009J` + `D-010A`–`D-010E` (`docs/DECISIONS.md`).
- Track A Recovery Results (`1` attempt each, `suspend_detected=False`):
  - `FM04` (`TabDPT`, `.venv-foundation`, `7,200s` cap): `PASS` in `1,862.938s` (`MAE=23.9026`, `RMSE=40.6506`, `CCC=0.9591`).
  - `SG02` (`ResNet-1D`, `.venv-signal-tf` CPU-only TF, `10,800s` cap): `PASS` in `5,082.375s` (`MAE=56.4174`, `RMSE=78.8366`, `CCC=0.8999`).
  - `SG03` (`InceptionTime`, `.venv-signal-tf` CPU-only TF, `n_regressors=1`, `10,800s` cap): `PASS` in `5,890.922s` (`MAE=75.0297`, `RMSE=108.2175`, `CCC=0.8418`).
- Consolidated Validation Summary (`n=3,060`, `35` image clusters):
  - Top-5 raw MAE (µm): `ML01` (`14.2536`), `FM03` (`14.3933`), `ML02` (`14.5582`), `ML04` (`14.7437`), `ML06` (`14.9827`).
  - Exploratory paired `ΔMAE` vs `ML01` 95% CI: `FM03` `+0.1396 [-0.4787, +0.8771]`.
  - Notebook `02_M04B_screening_completion_analysis.ipynb` created; `nbconvert --execute` blocked by Windows App Control on `_zmq` (`M04B_NOTEBOOK_EXECUTION_LOG.txt`); 8 figures rendered via `matplotlib`; `44` unit tests `OK`; independent MAE/RMSE recomputation `max_diff=0.0`.
- Next: Stop after M04B and await researcher review of `for_review/result_run_12_M04B.md` and `M04B_review_package.zip`.

## EXP-010 — Milestone M05: Budget-Controlled HPO (Partial — Optuna TPE Blocked Pending `.venv-hpo` Approval)
- Date: 2026-11-27
- Run ID: `M05_20261127_212657_DESKTOP-CQB09OU`
- Status: PARTIAL / BLOCKED (Stage A preflight, Stage B 9/9 `scientific_v1` inner-CV baselines, Stage C `FM03` 3/3 discrete trials, and Stage D `RF01`/`RF02` anchors COMPLETE; Stage C Optuna TPE and Stages E/F/G BLOCKED because `optuna` is not installed in any of the 8 `.venv*` environments).
- Approved Governance: `D-009A`–`D-009J` + `D-010A`–`D-010E` + `D-011A`–`D-011J` (`docs/DECISIONS.md`).
- Inner CV (`12,216` train rows, 3-fold `Series + Image`: `4,056 / 4,074 / 4,086`, zero val/test exposure):
  - `ML01` (`14.6950`), `ML02` (`14.7406`), `FM03` (`14.7566` -> `14.7029` at `n_estimators=16`), `ML04` (`15.0640`), `ML06` (`15.4785`), `ML05` (`15.5040`), `DL02` (`16.5251`, D-011C refit), `DL03` (`17.0795`), `SG06` (`22.7491`).
  - Anchors: `RF01` (`116.7902`), `RF02` (`51.9789`), `RF05` (`FAILED` non-finite refit loss on fold 2).
- HPO Budget Used: `2,407.67 s / 43,200.0 s` (`5.57%`).
- Next: Await researcher approval of isolated `.venv-hpo` (`optuna==5.1.0`) installation per `M05_OPTUNA_INSTALLATION_PROPOSAL.md`.

## EXP-011 — Milestone M05C: HPO Continuation, RF05 Numerical Recovery & Scientific Closure
- Date: 2026-11-30
- Run ID: `M05C_20261130_113526_DESKTOP-CQB09OU` (Continuation of `M05_20261127_212657_DESKTOP-CQB09OU`)
- Status: COMPLETE (95/95 scientific slots accounted; 84/84 new TPE trials COMPLETE with 0 failures; RF05 fold 2 controlled retry PASS; immutable freeze + final refit + post-HPO validation 12/12 PASS; 0 test-partition exposure)
- Approved Governance: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F` (`docs/DECISIONS.md`).
- Environment & Reconciliation: Provisioned isolated `.venv-hpo` (`optuna==5.1.0`, `PyYAML==6.0.4`); 8 existing `.venv*` unchanged; reconciled 8 initial Run 13 `KeyError` launches as `PRE_FIT_TECHNICAL_FAILURE_EXEMPT`; cumulative HPO worker budget = `17,858.17 s / 43,200.0 s` (`41.34%`).
- Post-HPO Validation Top-7 (`n=3,060` Protocol A raw MAE µm):
  - #1 `FM03` TabICLv2 (`n_estimators=16`): `14.3711` (`RMSE=29.1121`, `CCC=0.9795`)
  - #2 `ML01` Extra Trees: `14.4145`; #3 `ML02` Random Forest: `14.5027`; #4 `ML05` LightGBM: `14.6393`; #5 `ML04` XGBoost: `14.7391`; #6 `ML06` CatBoost: `15.0955`; #7 `DL03` RealMLP: `15.9708` (`-0.6891` vs M04B).
- Next: Stop after M05C scientific closure and await researcher review of `for_review/result_run_14_M05C.md` and `M05C_review_package.zip` before M06 or Protocol B/C.

## EXP-012 — Milestone M06: Comparative Robustness Benchmark, Frozen Model Inference & Reliability Analysis
- Date: 2026-11-30
- Run ID: `M06_20261130_182450_DESKTOP-CQB09OU`
- Status: PARTIAL_COMPLETE (13 / 15 full-sweep models READY & COMPLETE across all 16 perturbations + CLEAN = 221 pairs / 676,260 prediction rows, 0 failed conditions; DL02 & RF05 BLOCKED_ARTIFACT_MISSING; FM04 TabDPT BLOCKED_CLEAN_PARITY; zero test-partition exposure; zero `.venv*` modifications)
- Approved Governance: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I` (`docs/DECISIONS.md`).
- M05C Corrective Preflight: Snapshotted all 48 repo Python files (`src/`, `scripts/`, `tests/`); reconciled all 16 active model configurations (`semantic_config_sha256` 16/16 exact match, confirming the 6 M05C hash discrepancies were raw JSON formatting differences).
- Comparative Robustness Leaderboard (`n=3,060` Protocol A validation, Raw Mean Corrupted MAE µm across 16 conditions):
  - #1 `DL04` TabR (M04A): `36.9227` (clean `23.9516`, `+54.16%`, worst `112.3780` on `P10_contrast_06`)
  - #2 `ML05` LightGBM: `39.4564` (clean `14.6393`, `+169.52%`)
  - #3 `ML02` Random Forest: `39.5207` (clean `14.5027`, `+172.51%`)
  - #4 `ML04` XGBoost: `39.7357` (clean `14.7391`, `+169.59%`)
  - #5 `ML01` Extra Trees: `39.7533` (clean `14.4145`, `+175.79%`)
  - #6 `DL05` TabM (M04A): `40.3153`; #7 `ML06` CatBoost: `41.2856`; #8 `FM03` TabICLv2: `41.8008`; #9 `DL03` RealMLP: `41.8481`; #10 `SG04` LITETime: `55.0452`; #11 `SG06` MultiROCKET-HYDRA: `55.9962`; #12 `RF02` Linear Regression: `70.8386`; #13 `RF01` Dummy Mean: `120.2711` (`0.0%` deg).
- Verification: Independent MAE/RMSE recomputation `max_diff=0.0` across all 221 pairs; `04_M06_comparative_robustness_analysis.ipynb` executed & exported to HTML (`exit=0`).
- Next: Stop after M06 and await researcher review of `for_review/result_run_15_M06.md`, `M06_review_package.zip`, and `M06_prediction_evidence.zip` before M07, recovery refits (`DL02`/`RF05`), or Protocol B/C.

## EXP-013 — Milestone M06B: Controlled Artifact Recovery, Foundation Parity & Comparative Robustness Closure
- Date: 2026-11-30
- Run ID: `M06B_20261130_205136_DESKTOP-CQB09OU` (Continuation of `M06_20261130_182450_DESKTOP-CQB09OU`)
- Status: PARTIAL (All 13 inherited M06 full-sweep models / 221 pairs / 676,260 rows verified intact; DL02 & RF05 recovered full `.pt` state_dicts with 0.0 reload diff but failed frozen 0.05 µm historical clean-parity gate [`RECOVERED_PARITY_FAIL`]; FM04 TabDPT seeded retry failed frozen 0.01 µm clean-parity gate [`BLOCKED_CLEAN_PARITY`]; 0 unauthorized corrupted conditions executed)
- Approved Governance: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H` (`docs/DECISIONS.md`).
- Corrective Reproducibility Closure (`D-014G`):
  - Zero-width validation count verified as **`796`** (`2,264` positive-width, `3,060` total) — Run 15 prose `770` was documentation-only.
  - `DL04` TabR inner-training & retrieval DB membership verified as **`9,774`** rows (`0` val/test overlap) — Run 15 prose `9,772` was a typo.
  - Complete source provenance, resource reconciliation, and independent NumPy metric recomputation (`max_diff=2.84e-14`) completed.
- Recovery & Parity Outcomes (1 attempt each, kept strictly separate as diagnostic evidence):
  - `DL02` FT-Transformer: `DL02_M06B_recovered_attempt_001.pt` persisted (`best_epoch=20` vs `17`), `recovered_mae=16.9424 µm` vs `18.3181 µm`, `max_abs_diff=75.72 µm` -> `RECOVERED_PARITY_FAIL`.
  - `RF05` DLM Retrained: `RF05_M06B_recovered_attempt_001.pt` persisted (`best_epoch=20` vs `2`, finite losses/grads), `recovered_mae=46.9649 µm` vs `23.8665 µm`, `max_abs_diff=194.16 µm` -> `RECOVERED_PARITY_FAIL`.
  - `FM04` TabDPT: Root cause proved (`torch.pca_lowrank` in `fit()` used unseeded global PyTorch RNG); seeded retry `mae=24.0424 µm` vs `23.9026 µm`, `max_abs_diff=52.64 µm` -> `BLOCKED_CLEAN_PARITY`.
- Next: Stop after M06B and await researcher review of `for_review/result_run_16_M06B.md`, `M06B_review_package.zip`, and `M06B_prediction_evidence.zip` before M07, stochastic/recovered-model evaluation, or Protocol B/C.

## EXP-014 — Milestone M07A: Controlled Brightness-Profile Preprocessing & Invariance Benchmark
- Date: 2026-12-01
- Run ID: `M07A_20261201_092725_DESKTOP-CQB09OU`
- Status: COMPLETE (24 / 24 variants, 72 / 72 grouped inner-fold fitting procedures, 1,224 / 1,224 fold-condition evaluations = 4,984,128 OOF prediction rows, 0 failures; 72 / 72 fitted artifacts persisted & reload-verified; zero val/test exposure)
- Approved Governance: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H`, `D-015A–J` (`docs/DECISIONS.md`).
- Corrective Closure (`D-015B`, `D-015D`): Documented `RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH` (`10,212/2,004` M05C vs `8,160/4,056` M06B) and recovered/snapshotted `src/evaluation/m06b_neural_recovery.py`.
- Key Pooled OOF Findings (`n=12,216`, 3,167 zero-width / 9,049 positive-width):
  - **Global Pareto Frontier (5 non-dominated variants):** `DL03__RP02` (`23.74 µm` clean / `25.95 µm` corrupted), `DL03__RP01` (`23.61 / 28.41`), `DL03__RP04` (`18.81 / 36.73`), `ML05__RP00` (`14.87 / 38.85`), `ML01__RP00` (`14.68 / 38.97`).
  - **SNV (`RP02`) Trade-off:** Reduces mean corrupted MAE by `29.16%–36.67%` and worst-condition MAE by `~100 µm` across all 4 models, with a `+7.30` to `+11.86 µm` clean MAE trade-off (`IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF`).
  - **Raw+SNV (`RP05`, 1,002 dims):** Preserves clean MAE (`15.27–16.45 µm`) but yields only modest corrupted gain on clean-trained models (`-4.51%` `DL03`, `-0.96%` `ML06`, slight loss on `ML01`/`ML05`), motivating M07B train-only augmentation.
- Verification: Independent NumPy recomputation `PASS` (`4,984,128` rows, `max_mae_diff=2.84e-14`, `max_rmse_diff=1.42e-14`); `06_M07A_controlled_preprocessing_analysis.ipynb` executed & exported to HTML (`exit=0`).
- Next: Stop after M07A and await researcher review of `for_review/result_run_17_M07A.md`, `M07A_review_package.zip`, and `M07A_prediction_evidence_*.zip` before M07B.

## EXP-015 — Milestone M07B: Controlled Training-Only Augmentation & Robust Representation Learning
- Date: 2026-12-01
- Run ID: `M07B_20261201_113741_DESKTOP-CQB09OU`
- Status: COMPLETE (17 / 17 new augmented variants + 8 inherited M07A `AU00` baselines = 25 balanced variants; 51 / 51 grouped inner-fold fitting procedures; 867 / 867 fold-condition evaluations = 3,530,424 new OOF prediction rows, 0 failures; 51 / 51 fitted artifacts persisted & reload-verified; zero val/test exposure)
- Approved Governance: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H`, `D-015A–J`, `D-016A–J` (`docs/DECISIONS.md`).
- M07A Corrective Closure (`D-016A`): Documented `M07B_M07A_DOCUMENTATION_ERRATUM.md` (verifying `DL03__RP04` worst condition = `P06_gnoise_10`, `104.22 µm`), `M07B_M07A_SOURCE_PROVENANCE.csv`, and `M07B_M07A_EXECUTION_SOURCE_COVERAGE.csv`.
- Key Pooled OOF Findings (`n=12,216` unaugmented validation rows across 3 grouped folds; `3,167` zero-width / `9,049` positive-width):
  - **Mixed Augmentation + Raw-SNV (`RP05 + AU04`) Synergy:** `ML05__RP05__AU04` (`20.9586 µm` clean / `24.1771 µm` mean corrupted / `31.2303 µm` worst-condition) and `ML01__RP05__AU04` (`20.9307` / `24.2740` / `31.3248`) both outperform M07A's best overall variant (`DL03__RP02`, `23.7357` / `25.9545`) on both clean MAE and mean corrupted MAE.
  - **Pareto Frontier B (Balanced Design, n=25; 7 non-dominated):** `ML05__RP05__AU04`, `ML01__RP05__AU04`, `ML01__RP05__AU02` (`19.7732 / 24.5190`), `ML01__RP05__AU01` (`18.1797 / 26.4322`), `ML01__RP05__AU03` (`15.2459 / 37.2545`), `ML05__RP00__AU00` (`14.8746 / 38.8506`), `ML01__RP00__AU00` (`14.6841 / 38.9663`).
- Verification: Independent NumPy recomputation `PASS` (`3,530,424` rows, `max_mae_diff=1.42e-14`, `max_rmse_diff=1.42e-14`); `63` unit tests `OK`; `9` `.venv*` & `16` protected files `all_unchanged=true`; `07_M07B_training_augmentation_analysis.ipynb` executed; `M07B_review_package.zip` (`12/12` required sources covered, `PASS`).
- Next: Stop after M07B and await researcher review of `for_review/result_run_18_M07B.md`, `M07B_review_package.zip`, and `M07B_prediction_evidence_{ML01,ML05,DL03}.zip` before M07C.

## EXP-016 — Milestone M07B-R: Corrective Reproducibility Closure & HY03 Architecture Design Preparation
- Date: 2026-12-01
- Run ID: `M07BR_20261201_150550_DESKTOP-CQB09OU`
- Parent Runs: `M07A_20261201_092725_DESKTOP-CQB09OU`, `M07B_20261201_113741_DESKTOP-CQB09OU`
- Status: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (Numerical Evidence: `ACCEPTED_EXPLORATORY_NUMERICAL_EVIDENCE` per `D-017A`; HY03 Design: `DESIGN_READY_FOR_RESEARCHER_REVIEW` per `D-017H–I`; Scientific Fitting/Inference/Predictions/Executable HY03: `0 / 0 / 0 / 0`).
- Approved Governance: `D-009A–J` through `D-017A–J` (`docs/DECISIONS.md`).
- Key Corrective Audit Outcomes:
  - **Original Archives:** `4 / 4` original M07B zip archives verified (`M07B_review_package.zip` `76` entries + `3` prediction zips, exact SHA-256 matches).
  - **Augmentation Erratum (`D-017B`):** `DOCUMENTATION_ERROR_CONFIRMED` — `AU01`–`AU04` are strictly photometric (brightness, contrast, Gaussian noise, mixed); zero structural blur/downsampling in M07B training. Preserved original `M07B_SCIENTIFIC_REPORT.md` (`E6B70C85...`) and created `M07B_SCIENTIFIC_REPORT_CORRECTED_v1.md` + `M07BR_AUGMENTATION_DOCUMENTATION_ERRATUM.md`.
  - **Source & Dependencies (`D-017C`, `D-017F`):** `src/features/m07a_representations.py` verified as `CURRENT_SOURCE_MATCHES_HISTORICAL_HASH` (`ED7B46475C4F12B571B780A5867690B0DF2B94A0D31D6C8EC0FE6A07582884DE`); `15` unique static project-local dependencies mapped.
  - **Membership, Augmentation & Eval Matrices (`D-017E`):** `12,216` inner-CV rows (`0` overlap, `3,167` zero-width / `9,049` positive-width, `36` groups); `12 / 12` augmentation matrices (`97,728` copies, `195,456` expanded instances) exact `array_sha256` & target preservation; `51 / 51` M07A evaluation matrices exact `array_sha256` & exact `np.array_equal` `source_row_id` alignment (`CLEAN` vs `P01–P16`).
  - **Baselines, Artifacts, Reload & Resources (`D-017G`):** `8` `AU00` pipelines (`24 / 24` `.pkl` present, `1,661,376` M07A rows, classified `VERIFIED_WITH_DOCUMENTED_LIMITATION`); `51 / 51` M07B `.pkl` raw-byte SHA-256 matches & `51 / 51` `HISTORICAL_RELOAD_NUMERIC_EVIDENCE_VERIFIED`; `51 / 51` attempts `COMPLETE` (`0` resume hits); `96.47 min` elapsed / `91.06 min` fit reconciled; `20` limitations documented (`M07BR_CONSOLIDATED_LIMITATIONS_REGISTER.csv`).
  - **Independent Metric Recomputation:** `PASS` across `289` variant-condition pairs (`3,530,424` rows, `max_mae_diff = 1.421e-14 µm`, `max_rmse_diff = 2.842e-14 µm`; M07A `DL03__RP04` worst condition `P06_gnoise_10` = `104.2180 µm`).
  - **HY03 Design Preparation (Design-Only, `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`):** `6` planning variants (`HY03-V01`..`V06`), `15` diagrams (`PNG` + `SVG`), exact analytical params (`61,056` per branch; `63,169` single; `126,273` concat; `132,481` gated), training/persistence/16-pt acceptance/worker-isolation contracts, and `M07D` Controls `A–G`.
- Next: Stop after Run 19 (`M07B-R`) and await explicit researcher review of `for_review/result_run_19_M07BR.md`, `M07BR_corrective_review_package.zip`, `M07C_HY03_design_review_package.zip`, and `M07C_HY03_DESIGN_SPECIFICATION_v1.md` before any M07C implementation or execution.

## EXP-017 — Milestone M07C: Controlled HY03 Dual-Stream Multiscale CNN Development (BLOCKED at Stage E Determinism Gate)
- Date: 2026-12-01
- Run ID: `M07C_20261201_154448_DESKTOP-CQB09OU`
- Status: `BLOCKED` (`0 / 18` scientific fitting procedures executed; `0` scientific evaluations; `0` new prediction rows; `0` fitted scientific artifacts).
- Approved Governance: `D-009A–J` through `D-018A–L` (`docs/DECISIONS.md`).
- Stages A & B (Corrective Preflight & Identity Verification): `PASS` — corrected Run 19 schema navigation (`3 / 3` M05C/M07B configs match), reconciled `30 / 32` evidence items (`2` `NOT_FOUND`), `51 / 51` worker results, `12,216` inner-CV rows (`0` overlap), `3 / 3` strict `AU04` matrices (`aug_sha256` & target exact), and `51 / 51` M07A evaluation matrices (`array_sha256` & exact `source_row_id` order).
- Stages C & D (Architecture Freeze & Implementation): Implemented `src/models/hy03_multiscale_cnn.py` (`63,169 / 126,273 / 132,481` params), `src/features/m07c_hy03_inputs.py`, `src/evaluation/m07c_hy03_persistence.py`, and `src/evaluation/m07c_hy03_training.py`.
- Stage E (Synthetic Readiness in `.venv-deep`, `cuda:0`):
  - Architecture shapes (`batch_size=1, 32`) & parameter counts (`63,169 / 126,273 / 132,481`): `PASS` for all `6` variants.
  - Strict CUDA Determinism (`torch.use_deterministic_algorithms(True, warn_only=False)`): **`BLOCKED_DETERMINISM`** for all `6` variants (`HY03-V01`..`V06`) due to `RuntimeError: adaptive_avg_pool2d_backward_cuda does not have a deterministic implementation` from `nn.AdaptiveAvgPool1d(8)`.
  - Per Section 25 (`Determinism failure policy`), strict determinism was NOT weakened, pooling was NOT substituted, CPU fallback was NOT used, and actual-data fitting was NOT started.
- Next: Stop after M07C `BLOCKED` closure and await researcher decision (`M07D_RESEARCHER_APPROVAL_REQUIRED.md`) on whether to replace `AdaptiveAvgPool1d(8)` with deterministic `AvgPool1d` or approve `warn_only=True` for that CUDA op.

## EXP-018 — Milestone M07C-R: Deterministic Equivalent Pooling Recovery & Bounded HY03 Scientific Continuation
- Date: 2026-12-01
- Run ID: `M07CR_20261201_161551_DESKTOP-CQB09OU`
- Parent Run: `M07C_20261201_154448_DESKTOP-CQB09OU` (`BLOCKED_DETERMINISM`, preserved unchanged)
- Status: `COMPLETE` (`18 / 18` grouped inner-CV fits accepted via 16-point gate, `306 / 306` fold-condition evaluations, `1,246,032` new OOF prediction rows, `18 / 18` fitted `.pt` artifacts persisted & reload-verified `<= 1e-5 µm`, `4,525.37 s` / `32,400.0 s` cumulative time).
- Approved Governance: `D-009A–J` through `D-019A–L` (`docs/DECISIONS.md`).
- Pooling Recovery (`HY03_v1.1_DeterministicEquivalentPooling`): Replaced `nn.AdaptiveAvgPool1d(8)` with persistent `250 x 8` `torch.matmul` buffer (`256` nonzeros of `1/32`); CPU float64 (`max_fwd=2.84e-14`, `max_grad=0.0`) & CUDA FP32 (`max_fwd=3.05e-5`, `max_grad=1.49e-8`) equivalence `PASS`; strict CUDA `torch.use_deterministic_algorithms(True, warn_only=False)` `PASS` across all `6 / 6` variants (`SYNTHETIC_READY`).
- Key Pooled OOF Findings (`n = 12,216` per condition; `3,167` zero-width / `9,049` positive-width):
  - `HY03-V05` (Dual Concat, `AU04`): `23.2967 µm` clean / `26.4306 µm` mean corrupted / `32.8748 µm` worst (`P08_bright_m40`).
  - `HY03-V02` (Single Raw, `AU04`): `22.0692 µm` clean / `26.7493 µm` mean corrupted / `34.2710 µm` worst (`P08_bright_m40`).
  - `HY03-V06` (Dual Gated, `AU04`): `21.2789 µm` clean / `26.7580 µm` mean corrupted / `35.5077 µm` worst (`P10_contrast_06`).
  - `HY03-V03` (Single SNV, `AU04`): `27.4834 µm` clean / `29.3602 µm` mean corrupted / `36.9812 µm` worst (`P14_impulse_002`).
  - `HY03-V01` (Single Raw, `AU00`): `17.0088 µm` clean / `41.1822 µm` mean corrupted; `HY03-V04` (Dual Concat, `AU00`): `17.1536 µm` clean / `41.2779 µm` mean corrupted.
  - **Global Pareto Comparison (Frontier B & C):** Zero `HY03` variants enter the global Pareto frontier; conventional augmented baselines (`ML05__RP05__AU04` `20.96 / 24.18`, `ML01__RP05__AU04` `20.93 / 24.27`, `ML01__RP05__AU02` `19.77 / 24.52`, `ML01__RP05__AU01` `18.18 / 26.43`, `ML01__RP00__AU00` `14.68 / 38.97`) dominate `HY03` in accuracy, robustness, and runtime.
- Verification: Independent NumPy recomputation `PASS` (`1,246,032` rows, `max_mae_diff=1.421e-14 µm`, `max_rmse_diff=1.421e-14 µm`); `08_M07CR_HY03_custom_architecture_analysis.ipynb` executed & exported to HTML (`exit=0`).
- Next: Stop after Run 21 (`M07C-R`) and await explicit researcher review before M07D ablations, candidate selection, or Protocol B/C.

## EXP-019 — Milestone M07D: Controlled Augmentation Attribution, Reproducibility Closure & Final Candidate Selection
- Date: 2026-12-01
- Run ID: `M07D_20261201_210337_DESKTOP-CQB09OU`
- Parent Runs: `M07A`, `M07B`, `M07B-R`, `M07C` (`BLOCKED`), `M07C-R` (`M07CR_20261201_161551_DESKTOP-CQB09OU`)
- Status: `COMPLETE` (Eligible Scope: `7 / 7` eligible variants = `21 / 21` grouped fits accepted via explicit 16-point gate, `357 / 357` evals, `1,453,704` new OOF prediction rows, `3,724.84 s` / `21,600.0 s` cumulative time; `DL03__RP05__AU04_UM01` appropriately blocked `BLOCKED_UPDATE_COUNT_MISMATCH`).
- Approved Governance: `D-009A–J` through `D-020A–L` (`docs/DECISIONS.md`).
- Corrective Closure & Infrastructure (`D-020C`, `D-020D`):
  - Verified Run 21 archives (`M07CR_review_package.zip`, `M07CR_prediction_evidence.zip`), `18 / 18` `.pt` artifacts, `18 / 18` target transforms, `18 / 18` reload probes, `10` inherited baseline pipelines, and `9` review findings (`M07D_M07CR_REVIEW_FINDINGS_REGISTER.csv`).
  - Implemented durable SQLite budget ledger (`m07d_budget.sqlite`), explicit 16-point atomic gate (`m07d_acceptance.py`), worker-level `array_sha256` verification (`m07d_provenance.py`), and `40+` negative acceptance/crash-restart tests (`OK`).
- RealMLP Schedule Audit (`D-020G`): `pytabkit==1.8.0` enforces `drop_last=True` (`70*127 = 8,890 != 140*63 = 8,820` updates/fold) and `coslog4`/`flat_cos` schedules -> `DL03__RP05__AU04_UM01` blocked.
- Key Attribution Findings (`n = 12,216` per condition; `3,167` zero-width / `9,049` positive-width):
  - **Clean Duplication (`CD01 - AU00`):** Negligible/negative robustness effect (`+0.05` `ML01`, `-0.27` `ML05`, `-0.48` `DL03`, `+2.07` `HY03_SINGLE`, `-0.04 µm` `HY03_DUAL` mean corrupted MAE).
  - **Augmentation Diversity (`AU04 - CD01` at matched `2N` size):** Drives essentially the entire robustness gain (`-14.78` `ML01`, `-15.24` `ML05`, `-13.62` `DL03`, `-16.50` `HY03_SINGLE`, `-14.81 µm` `HY03_DUAL` mean corrupted MAE) alongside clean (`+3.98` to `+6.88 µm`) and zero-width (`+6.18` to `+11.40 µm`) trade-offs.
  - **Update-Matched Augmentation (`AU04_UM01 - AU00`, `6,400 == 6,400` updates):** `HY03_SINGLE_RAW__AU04_UM01` (50 epochs) achieves `20.4119 µm` clean / `24.3435 µm` mean corrupted MAE (`-16.8387 µm` vs `AU00`) and enters Global Pareto Frontier C alongside `ML05__RP05__AU04` (`20.96 / 24.18`), `ML01__RP05__AU04` (`20.93 / 24.27`), `ML01__RP05__AU02` (`19.77 / 24.52`), `ML01__RP05__AU01` (`18.18 / 26.43`), `DL03__RP05__AU03` (`16.28 / 37.96`), and `ML01__RP00__AU00` (`14.68 / 38.97`).
- Verification: Independent NumPy recomputation `PASS` (`1,453,704` rows, `max_mae_diff=2.842e-14 µm`, `max_rmse_diff=2.842e-14 µm`, `max_decomp_err=0.0`); `09_M07D_controlled_augmentation_attribution_analysis.ipynb` executed & exported to HTML (`exit=0`).
- Next: Stop after Run 22 (`M07D`) and await explicit researcher approval of `M07D_PROPOSED_FINALIST_ROSTER.md` and `M08_RESEARCHER_APPROVAL_REQUIRED.md` before Protocol B, 5-fold sensitivity, LOSO, or Reference Track.

## EXP-020 — Milestone M08A: Frozen Multi-Paradigm Benchmark & Stricter Grouped Internal Robustness Evaluation
- Date: 2026-12-02
- Run ID: `M08A_20261201_232116_DESKTOP-CQB09OU`
- Parent Runs: `M07D_20261201_210337_DESKTOP-CQB09OU`, `M05C_20261130_113526_DESKTOP-CQB09OU`, `M03_20261126_132016_DESKTOP-CQB09OU`
- Status: `COMPLETE` (`66 / 66` authorized grouped attempts executed in `18,400.47 s` / `57,600.0 s` cumulative cap; `62 / 66` `ACCEPTED` = `6,711,804` prediction rows covering `20 / 22` complete pipelines: `11 / 11` Track II finalists + `11 / 13` Track I baselines; `SG06__RP00__AU00` fold 0 and `FM03__RP00__AU00` folds 0–2 rejected honestly by `G08_RELOAD_PARITY` with zero retries).
- Approved Governance: `D-009A–J` through `D-021A–L` (`docs/DECISIONS.md`).
- Protocol & Data Integrity:
  - Protocol B 3-fold `Series + Image` grouped CV (`protocol_b_series_image_3fold.csv`, `19,098` rows: `4,900` zero-width, `14,198` positive-width; `0` `image_group` cross-fold overlap).
  - Fresh fold-local `AU04` (`namespace=80023`) and `51` canonical evaluation matrices (`3` folds x `17` conditions `CLEAN + P01–P16`) verified via worker-level `array_sha256` checks.
  - All `9` virtual environments and protected files verified unchanged before/after (`env_unchanged=True`, `protected_unchanged=True`).
- Key Scientific Findings (`19,098` OOF per condition; no composite weighting):
  - **Track I Clean Accuracy Winner:** `B01 ML01__RP00__AU00` (`Extra Trees`) achieved `14.7992 µm` clean MAE (`CCC = 0.9737`), `39.0463 µm` mean corrupted MAE, and `132.7816 µm` worst-condition MAE (`P10_contrast_06`).
  - **Track II Robustness Winner:** `E10 HY03_SINGLE_RAW__RP00__AU04_UM01` (`HY03-V01`, 50 epochs) achieved `24.0051 µm` mean corrupted MAE (`18.5311 µm` clean MAE, `34.2907 µm` worst-condition MAE), ahead of `E03 ML01__RP05__AU04` (`20.6025 / 24.1568 µm`), `E04 ML05__RP05__AU04` (`20.7530 / 24.2057 µm`), and `E06 DL03__RP05__AU04` (`22.3355 / 24.3254 µm`).
  - **Pareto Frontier A (`clean_mae_um`, `mean_corrupted_mae_um`):** `ML01__RP00__AU00`, `ML02__RP00__AU00`, and `HY03_SINGLE_RAW__RP00__AU04_UM01`.
- Verification: Pure-NumPy independent recomputation `PASS` (`20 / 20` pipelines, `max_abs_diff <= 1e-12`); `tests/test_m08a_governance_and_integration.py` `PASS` (`6 / 6` test suites); `10_M08A_protocol_b_multi_paradigm_robustness_analysis.ipynb` + `.html` generated; partitioned archives verified (`M08A_review_package.zip` + `4` `M08A_prediction_evidence_*.zip` + `M08A_PREDICTION_ARCHIVE_INDEX.csv` + `SHA256SUMS.txt`).
- Next: Stop after Run 23 (`M08A`) and await explicit researcher review before `M08B` (5-fold sensitivity / LOSO), `M08C` (cluster-aware statistics), Reference Track, or `M09` manuscript finalization.

## EXP-021 — Milestone M08A-R: Read-Only Protocol Reconciliation, Metric Correction & Reproducibility Closure
- Date: 2026-12-02
- Run ID: `M08AR_20261202_105208_DESKTOP-CQB09OU`
- Parent Run: `M08A_20261201_232116_DESKTOP-CQB09OU` (`PARTIAL_WITH_PROTOCOL_DEVIATION` per `D-022B`)
- Status: `COMPLETE` (Strictly read-only corrective audit: `0` new scientific fits, `0` new inferences, `0` new reload probes, `0` new augmentations).
- Approved Governance: `D-022A–D-022L` (`docs/DECISIONS.md`).
- Reconciliation & Provenance Outcomes:
  - Verified `5/5` parent Run 23 ZIP archives and `62/62` prediction `.csv.gz` members (`6,711,804` rows, `0` duplicate keys, `0` NaNs, exact `MANwidth` & clipping).
  - Reconciled exact `D-021E`/`D-021F` roster (`22` unique approved): `16` matching definitions, `1` `E11` naming-only discrepancy resolved via `.pt` audit (`HY03_DUAL_CONCAT__RP05__AU04` is `HY03-V06` Dual Gated, `132,481` trainable params, `100` epochs), `5` missing approved (`E03, E04, E05, E09, E10`), `5` unauthorized substitutes separated (`15` slots, `1,623,330` rows).
  - Audited `12/12` `HY03` `.pt` target standardizers (`ddof=0`, `epsilon=1e-08`, `float64` exact match), `51/51` evaluation matrices, `3/3` `AU04` matrices (`namespace=80023`), read-only `m08a_budget.sqlite` (`66` rows: `62 ACCEPTED`, `4 FAILED`), and `1,056` (`66 × 16`) gate records.
- Corrected Scientific Findings (`RAW` primary policy per `D-022D`/`D-022E`):
  - **Raw vs Nonnegative Erratum:** Under primary `RAW` metrics, `ML01__RP05__AU04` (`24.1568 µm` raw mean corrupted MAE, `20.6025 µm` clean) outperforms `ML05__RP05__AU04` (`24.3160 / 20.8631 µm`) and `HY03_SINGLE_RAW__RP00__AU04_UM01` (`24.4514 / 18.9406 µm`).
  - **Observed 20-Pipeline Raw Pareto Frontier:** `ML01__RP00__AU00`, `ML02__RP00__AU00`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, and `ML01__RP05__AU04`.
  - Restored analytical tolerances `±5/±10/±20/±50 µm` (excluding `30 µm`) and corrected zero-width label (`zero_width_prediction_above_5um_rate`).
- Verification: `tests/test_m08ar_analysis_only.py` `PASS` (`2/2`); `env_unchanged=True` (`9/9`); `all_protected_unchanged=True`; `M08AR_review_package.zip` (`1,677,272` B, `115` entries) & `M08AR_historical_execution_evidence.zip` (`686,378` B, `559` entries) verified with `INTERNAL_SHA256_MANIFEST.csv`; `11_M08AR_protocol_reconciliation_and_corrected_analysis.ipynb` + `.html` generated.
- Next: Stop after Run 24 (`M08A-R`) and await explicit researcher approval for `M08A-C` (`5` missing approved pipelines) and/or conditional `SG06`/`FM03` recovery.

## EXP-022 — Milestone M08A-C: Bounded Approved-Scope Completion & Corrected Execution Infrastructure
- Date: 2026-12-02
- Run ID: `M08AC_20261202_114234_DESKTOP-CQB09OU`
- Parent Runs: `M08A_20261201_232116_DESKTOP-CQB09OU` (`PARTIAL_WITH_PROTOCOL_DEVIATION`), `M08AR_20261202_105208_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Status: `COMPLETE` (Bounded missing-scope completion: `5/5` authorized pipelines (`E03, E04, E05, E09, E10`), `15/15` grouped fits `ACCEPTED` via transactional `G16` verification, `255/255` evals, `1,623,330` new prediction rows, `3,506.81 s` / `10,800.0 s` cumulative cap, `0` failures, `0` retries).
- Approved Governance: `D-023A–D-023L` (`docs/DECISIONS.md`), `M08AC_D021_AUTHORIZATION_MAPPING_ERRATUM.md`.
- Infrastructure & Data Integrity:
  - Immutable `D-023G` allowlist (`allowlist_sha256` bound to `m08ac_budget.sqlite`), append-only `lifecycle_events`, exclusive `attempt_001` dirs, synthetic 64-row deterministic probe (`max_diff <= 5.68e-14 µm` on readiness), label-free inference isolation, separate target scoring, and `tests/test_m08ac_governance_and_integration.py` `PASS` (`4/4`).
  - Generated `9` fold-local `AU01–AU03` matrices (`namespace=80023`), reused verified `AU04` (`3` folds) and `51` canonical eval matrices; `env_unchanged=True` (`9/9`).
- Integrated Protocol B Findings (`20/22` unique complete pipelines: `11/13` Track I, `11/11` Track II; `6,493,320` integrated approved complete rows; `SG06` partial `2/3` folds & `FM03` rejected `0/3` folds preserved unchanged):
  - **Best Overall Raw Mean Corrupted MAE:** `E05 ML01__RP05__AU02` (`24.0839 µm` mean corrupted, `19.3038 µm` clean, `34.2177 µm` worst `P08_bright_m40`), ahead of `E07 ML01__RP05__AU04` (`24.1568 / 20.6025 µm`), `E08 ML05__RP05__AU04` (`24.3160 / 20.8631 µm`), and `E06 HY03_SINGLE_RAW__RP00__AU04_UM01` (`24.4514 / 18.9406 µm`).
  - **Representation (`RP02` vs `RP05` under `AU04`):** `E10 ML01__RP02__AU04` achieved the lowest worst-condition MAE (`29.7698 µm` on `P11_gamma_07`), but degraded clean (`25.5706 vs 20.6025 µm`) and zero-width (`29.0170 vs 20.3237 µm`) MAE compared to `E07 ML01__RP05__AU04`.
  - **Integrated Pareto Frontier C (`RAW` Primary):** `B01/E01 ML01__RP00__AU00` (`14.7992, 39.0463`), `B02 ML02__RP00__AU00` (`14.9483, 38.8854`), `E03 ML01__RP05__AU03` (`15.1808, 37.6387`), `E04 ML01__RP05__AU01` (`18.1481, 26.7822`), `E06 HY03_SINGLE_RAW__RP00__AU04_UM01` (`18.9406, 24.4514`), and `E05 ML01__RP05__AU02` (`19.3038, 24.0839`).
- Verification & Deliverables: `M08AC_review_package.zip` (`1,315,802` B, `244` entries), `M08AC_execution_evidence.zip` (`204,460` B, `174` entries), `M08AC_prediction_evidence_ML01.zip` (`22,193,996` B, `13` entries), `M08AC_prediction_evidence_DL03.zip` (`4,938,222` B, `4` entries) all verified with `INTERNAL_SHA256_MANIFEST.csv`; `12_M08AC_approved_scope_completion_and_integrated_protocol_b_analysis.ipynb` + `.html` generated.
- Next: Stop after Run 25 (`M08A-C`) and await explicit researcher review before `SG06`/`FM03` recovery, `M08B` (5-fold / LOSO), Reference Track, `M08C` statistical inference, or `M09`.

## EXP-023 — Milestone M08A-F: Bounded Foundation & Signal Numerical Diagnostics, Corrective Infrastructure Closure and Prospective Recovery Planning
- Date: 2026-12-02
- Run ID: `M08AF_20261202_141256_DESKTOP-CQB09OU`
- Parent Runs: `M08A_20261201_232116_DESKTOP-CQB09OU` (`PARTIAL_WITH_PROTOCOL_DEVIATION`), `M08AR_20261202_105208_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`), `M08AC_20261202_114234_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Status: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`11/12` synthetic diagnostic jobs `COMPLETED`, `1` `FAILED` [`FM-D06` Tier R `use_amp=False` in `13.81 s`], `796.88 s` / `3,600.0 s` cumulative diagnostic cap; `0` actual-data scientific fits/inferences).
- Approved Governance: `D-024A–D-024L` (`docs/DECISIONS.md`).
- Corrective Infrastructure & Historical Audit (`D-024D`, `D-024E`, `D-024H`):
  - Audited Run 25 `gate_report.json` (`15/15` prediction hashes match, `0/15` gate hashes match due to postcommit overwrite -> `HISTORICAL_PRECOMMIT_BYTES_UNAVAILABLE`).
  - Implemented `m08af_budget.py` & `m08af_acceptance.py` (immutable `gate_precommit.json` vs `acceptance_transaction_record.json` vs `gate_postcommit_verification.json` vs `publication_verification.json`, idempotent restart publication, ordered membership verification, `NOT_RECORDED` uninstrumented epoch/update semantics, `G08`-before-inference refusal, complete-attempt overrun events); `tests/test_m08af_corrective_infrastructure.py` `PASS` (`4/4`).
  - Verified `SG06__RP00__AU00__fold_0.pkl`, `FM03` folds 0–2 `.npz` contexts, local `tabicl-regressor-v2-20260212.ckpt`, and `4/4` historical paired probes (`SG06` f0 `3.0518e-5 µm`; `FM03` f0–2 `6.1035e-5`, `0.017395`, `0.004593 µm`).
- Synthetic Numerical Diagnostic Findings (`namespace=26026`, `Tier S` `1,024/64`, `Tier R` `12,852/128`):
  - **`SG06` (`SG-D01`–`SG-D06`):** `6/6` `COMPLETED`; exact `0.000000 µm` discrepancy across all `9` comparisons (same-object, reloaded, Tier S/R orig-vs-reloaded, `float32`/`float64`, `C`/`F` layout, `n_jobs=16` vs `1`).
  - **`FM03` (`FM-D01`–`FM-D06`):** `5/6` `COMPLETED`, `FM-D06` (`Tier R`, `use_amp=False`) `FAILED` in `13.81 s` within `24 GiB` VRAM; same-context repeat = `0.000000 µm`; Tier R `use_amp='auto'` context reconstruction (`FM-D05`) = `0.063560 µm` max / `0.011038 µm` mean (`117/128` > `1e-5 µm`); Tier S `use_amp='auto'` vs `False` = `0.407669 µm` max.
- Prospective Recovery Proposals (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`): `SG06` Option S-A (`1e-4 µm` same-artifact reload contract) and `FM03` Option F-B (`use_amp='auto'` context reconstruction under prospective `<= 0.10 µm` contract) or fallback preservation (`S-D`/`F-D`).
- Verification & Deliverables: `env_unchanged=True` (`9/9`); `M08AF_review_package.zip` (`399,075` B, `65` entries), `M08AF_execution_evidence.zip` (`53,010` B, `37` entries), `M08AF_synthetic_prediction_evidence.zip` (`22,781` B, `13` entries), `M08AF_historical_readonly_evidence.zip` (`20,466` B, `17` entries) verified with `INTERNAL_SHA256_MANIFEST.csv`; `13_M08AF_foundation_signal_numerical_diagnostics.ipynb` + `.html` generated.
- Next: Stop after Run 26 (`M08A-F`) and await explicit researcher review before `M08A-FR`, `M08B1`, `M08B2`, Reference Track, `M08C`, or `M09`.

## EXP-024 — Milestone M08A-FR: Bounded Foundation & Signal Scientific Recovery, Executable Acceptance Closure and Integrated Protocol B Final Evaluation
- Date: 2026-12-02
- Run ID: `M08AFR_20261202_150110_DESKTOP-CQB09OU`
- Parent Runs: `M08A_20261201_232116_DESKTOP-CQB09OU`, `M08AR_20261202_105208_DESKTOP-CQB09OU`, `M08AC_20261202_114234_DESKTOP-CQB09OU`, `M08AF_20261202_141256_DESKTOP-CQB09OU`
- Status: `COMPLETE_FULL_APPROVED_PROTOCOL_B_CLOSURE` (`4/4` authorized slots `FINALIZATION_VERIFIED`, `430,848` new accepted predictions, `5,377.24 s` / `23,400.0 s` cumulative cap).
- Approved Governance: `D-025A–D-025L` (`docs/DECISIONS.md`).
- Corrective Infrastructure & Start Gate (`D-025E`):
  - Implemented `src/evaluation/m08afr_ledger.py` (11-state recovery lifecycle, strict caps, monotonic deadlines, immutable `gate_precommit.json` / `acceptance_transaction_record.json` / `gate_postcommit_verification.json` / `publication_verification.json`, idempotent publish), `src/evaluation/m08afr_gates.py`, `scripts/m08afr_sg06_worker.py`, `scripts/m08afr_fm03_worker.py`, `scripts/m08afr_scoring_worker.py`, and `scripts/run_m08afr_controller.py`.
  - `tests/test_m08afr_controller_integration.py` `PASS` (`5/5` test groups) -> `M08AFR_CORRECTIVE_START_GATE.json`.
- Bounded Scientific Recovery Results:
  - **`SG06-F0-SA` (`SG06__RP00__AU00` fold 0):** `G08` `PASS` (`synthetic_max_abs_diff = 0.0 µm`, `historical_replay_max_abs_diff = 3.0517578125e-05 µm <= 1e-4 µm`; `0` refits, `1` replay, `540.02 s`, `106,182` rows).
  - **`FM03-F0-FB`..`F2-FB` (`FM03__RP00__AU00` folds 0–2):** `G08` `PASS` (`context_max_abs_diff = 0.0, 0.008667, 0.009163 µm <= 0.10 µm`; `6` context constructions, `Context B` kept alive through `G08` & 17-condition inference; `1,625.83 s`, `1,604.69 s`, `1,606.70 s`; `324,666` rows).
- Integrated Protocol B Closure (`D-025H`):
  - **Coverage:** `22/22` unique approved complete pipelines (`13/13` Track I, `11/11` Track II, `7,142,652` rows).
  - **Recovered Pipelines:** `FM03__RP00__AU00` (`B09`: `raw_clean_mae = 14.9588 µm`, `raw_clean_ccc = 0.9728`, `raw_mean_corrupted_mae = 41.6852 µm`) and `SG06__RP00__AU00` (`B11`: `raw_clean_mae = 23.8174 µm`, `raw_clean_ccc = 0.9673`, `raw_mean_corrupted_mae = 50.5938 µm`).
  - **Pareto Frontier C (`RAW` Primary):** Unchanged `6` winners (`ML01__RP00__AU00`, `ML02__RP00__AU00`, `ML01__RP05__AU03`, `ML01__RP05__AU01`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, `ML01__RP05__AU02`).
- Verification & Deliverables: `env_unchanged=True` (`9/9`), `prohibited_operations_count=0`; `M08AFR_review_package.zip`, `M08AFR_execution_evidence.zip`, `M08AFR_prediction_evidence_SG06.zip`, `M08AFR_prediction_evidence_FM03.zip`, `M08AFR_numerical_probe_evidence.zip` verified with `INTERNAL_SHA256_MANIFEST.csv` & `M08AFR_SHA256SUMS.txt`; `14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb` + `.html` generated; future `M08B1`/`M08B2`/Reference Track/`M08C` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly after Run 27 (`M08A-FR`, `D-025L`) and await explicit researcher authorization before `M08B1`, `M08B2`, Reference Track, `M08C`, or `M09`.

## EXP-025 — Milestone M08B1: Frozen Five-Fold Grouped Sensitivity Evaluation, Executable Reproducibility Closure and Matched Protocol B Scientific Analysis
- Date: 2026-12-03
- Run ID: `M08B1_20261203_163201_DESKTOP-CQB09OU`
- Parent Runs: `M08A_20261201_232116_DESKTOP-CQB09OU`, `M08AR_20261202_105208_DESKTOP-CQB09OU`, `M08AC_20261202_114234_DESKTOP-CQB09OU`, `M08AF_20261202_141256_DESKTOP-CQB09OU`, `M08AFR_20261202_150110_DESKTOP-CQB09OU`
- Status:
  - Corrective Infrastructure: `COMPLETE`
  - Scientific Numerical Coverage: `PARTIAL` (`10/12` complete 5-fold pipelines [`3,246,660` rows], `1/12` partial [`FM03__RP00__AU00` `4/5` folds, `259,488` rows], `1/12` failed [`HY03_SINGLE_RAW__RP00__AU04_UM01` `0/5` folds]; `54/60` slots `FINALIZATION_VERIFIED`, `3,506,148` total accepted new predictions)
  - Procedure Acceptance: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
  - Overall Run 28: `PARTIAL_SCIENTIFIC_COVERAGE`
- Approved Governance: `D-026A–D-026L` (`docs/DECISIONS.md`), `M08B1_D025_AUTHORIZATION_MAPPING_ERRATUM.md`, `M08B1_RUN26_FMD06_INTERPRETATION_ERRATUM.md` (`FM-D06` = `GPU_VRAM_BUDGET_EXCEEDED` `~22,678.0 MiB` vs `19,545.8 MiB` on authorized synthetic AMP-disabled diagnostic).
- Corrective Infrastructure & Data Identity:
  - Recovered Run 27 source read-only; implemented `m08b1_ledger.py` (12-state SQLite `m08b1_scientific_budget.sqlite`), `m08b1_gates.py` (`G01–G16` crosswalk + cryptographic `G08` token), `m08b1_fit_worker.py`, `m08b1_fm03_worker.py`, `m08b1_scoring_worker.py`, and `run_m08b1_controller.py`.
  - Froze pre-execution source manifest (`M08B1_PREEXECUTION_SOURCE_MANIFEST.json`); `tests/test_m08b1_controller_integration.py` `PASS` (`5/5` tests).
  - Verified `protocol_b_series_image_5fold.csv` (`19,098` obs, `36` Series+Image groups), repartitioned `51` historical eval matrices into `85` 5-fold matrices (`100%` exact row equality), and generated/verified `20` fresh training-only augmentation matrices (`namespace=80028`, `PCG64`, `611,136` expanded rows).
- Execution & Operation Accounting:
  - `60` attempts registered, `54` `FINALIZATION_VERIFIED`, `5` `FAILED_FITTING_OR_CONTEXT` (`HY03_SINGLE_RAW__RP00__AU04_UM01__F0..F4` due to `TypeError: load_hy03_v11_artifact() missing 1 required positional argument: 'variant_id'`), `1` `FAILED_G08` (`FM03__RP00__AU00__F0`: `A1_vs_A2` & `A1_vs_B1` `0.1241 µm > 0.10 µm`).
  - `55` non-FM03 fits started / `50` completed; `5` FM03 primary contexts started / `10` total context constructions completed; `918` eval conditions; `3,506,148` accepted predictions; `20,053.23 s` / `57,600.0 s` cumulative cap; `0` automatic retries.
- Matched 3-Fold vs 5-Fold Sensitivity (`10/12` Complete Pipelines):
  - Rankings & Pareto Frontier C5 (`5` members: `ML01__RP00__AU00`, `ML02__RP00__AU00`, `ML01__RP05__AU03`, `ML01__RP05__AU01`, `ML01__RP05__AU02`) remained consistent across all comparable pipelines (`E03/E04/E05/E07/E08/E10/B02/E09` improved slightly on CLEAN by `-0.07` to `-0.40 µm`; `B11 SG06` retained `P14_impulse_002` sensitivity `175.9583 µm`).
- Verification & Deliverables: `env_unchanged=True` (`9/9`), historical files unchanged; `25` PNG+SVG figures & `15_M08B1_five_fold_grouped_sensitivity_analysis.ipynb` (`.html` `299,479` B) executed on `krkcmd-research-newpc`; `M08B1_review_package.zip`, `M08B1_execution_evidence.zip`, `M08B1_numerical_probe_evidence.zip`, `M08B1_data_identity_evidence.zip`, `M08B1_prediction_evidence_*.zip` (5 splits), and `M08B1_rejected_evidence.zip` verified with `INTERNAL_SHA256_MANIFEST.csv`; proposed `M08B2`/LOSO, Reference Track, and `M08C` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-026L`) and await explicit researcher review before `M08B2` (LOSO), Reference Track, `M08C`, or any corrective re-authorization.

## EXP-026 — Milestone M08B1-R: Bounded HY03 Existing-Artifact Recovery, Executable Corrective Closure and Integrated Five-Fold Sensitivity Analysis
- Date: 2026-12-04
- Run ID: `M08B1R_20261204_012925_DESKTOP-CQB09OU`
- Parent Run: `M08B1_20261203_163201_DESKTOP-CQB09OU` (`PARTIAL_SCIENTIFIC_COVERAGE`)
- Status:
  - Corrective Infrastructure: `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`
  - Artifact Eligibility (Pre-Load): `ALL_FIVE_ELIGIBLE`
  - HY03 Recovery Coverage: `FAILED` (`0/5` folds accepted, `0` new scientific predictions)
  - Integrated Five-Fold Coverage: `ORIGINAL_RUN28_COVERAGE_PRESERVED` (`10/12` complete pipelines `3,246,660` rows + `4/5` `FM03` `259,488` rows = `3,506,148` accepted rows)
  - Overall Run 29: `FAILED`
- Approved Governance: `D-027A–D-027L` (`docs/DECISIONS.md`).
- Historical Run 28 Audit & Reconciliation (`D-027D`, `D-027F`, `D-027I`):
  - Verified all `10` Run 28 ZIPs (`1,501` entries, `1,491` internal checksums); audited `m08b1_scientific_budget.sqlite` read-only (`60` attempts, `54` `FINALIZATION_VERIFIED`, `5` `FAILED_FITTING_OR_CONTEXT`, `1` `FAILED_G08`).
  - Reconciled Run 28 failed-attempt timestamps (`DERIVED_FROM_RECORDED_TIMESTAMPS`), HY03 fitting completion (`FITTED_ARTIFACT_PERSISTED_RELOAD_INVOCATION_FAILED`), and probe availability (`ORIGINAL_FITTED_OBJECT_PROBE_NOT_AVAILABLE`); preserved `FM03` fold 0 `FAILED_G08` (`0.1241 µm > 0.10 µm`).
  - Verified all `5` original `HY03` `.pt` binaries, `AU04` matrices, expected `TargetStandardizer` stats (`float64`, `ddof=0`, floor `1e-8`), and `load_hy03_v11_artifact` signature (`artifact_path, variant_id, device`).
- Corrective Controller & Integration Tests (`D-027E`):
  - Implemented `m08b1r_ledger.py` (15-state SQLite `m08b1r_recovery_budget.sqlite`, `finally` failed-attempt timing, immutable precommit/tx/postcommit/publication/accounting/disposition records), `m08b1r_gates.py` (evidence-driven `G01–G16`, actual `G16` postcommit linkage), `m08b1r_hy03_worker.py` (no training path), `m08b1r_scoring_worker.py`, and `run_m08b1r_controller.py`; `tests/test_m08b1r_controller_integration.py` `PASS` (`5/5` tests).
- Bounded Recovery Outcome (`D-027H`, `D-027J`, `D-027L`):
  - All `5` slots (`E06-F0..F4`) executed `loads_started=2` (`10/10` total load capacity consumed) and failed at `BLOCKED_FITTED_STATE` due to `KeyError: 'mean'` in `_verify_loaded_state` (`TargetStandardizer.to_dict()` uses `mu_train` and `sd_train`).
  - Measured non-zero failed elapsed times recorded (`3.641s, 3.610s, 3.516s, 3.422s, 3.406s`; total `17.595 s <= 3,000.0 s` cap); `0` automatic retries, `0` refits, `0` FM03 operations.
- Verification & Deliverables: `env_unchanged=True` (`9/9`), protected historical files unchanged; `5` figures (`PNG`+`SVG`) and executed `16_M08B1R_hy03_artifact_recovery_and_integrated_sensitivity.ipynb` (+ `.html`) generated on `krkcmd-research-newpc`; `6` verified ZIPs in `for_review/` (`M08B1R_SHA256SUMS.txt`, including `M08B1R_rejected_evidence.zip` and zero-prediction manifest); future `M08B2`/LOSO, Reference Track, and `M08C` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-027L`) and await explicit researcher review before authorizing a fix-and-rerun for `HY03` (`mu_train`/`sd_train` key alignment + `KeyError` systemic containment) or proceeding to `M08B2` (LOSO).

## EXP-027 — Milestone M08B2: Frozen Leave-One-Series-Out (Protocol C) Generalization Evaluation, Actual-Dependency Readiness, and Controlled Robustness Assessment
- Date: 2026-12-04
- Run ID: `M08B2_20261204_020217_DESKTOP-CQB09OU`
- Parent Run: `M08B1R_20261204_012925_DESKTOP-CQB09OU` (`FAILED` corrective recovery; Run 28 5-fold scientific coverage preserved)
- Status:
  - Scientific Coverage: `COMPLETE_WITH_NO_LIMITATIONS` (`32/32` slots `FINALIZATION_VERIFIED`, `8/8` pipelines complete across all 4 LOSO folds)
  - Synthetic Readiness: `PASS_WITH_DOCUMENTED_TIMEOUT` (`SR02/03/06/07/08` PASS with `0.0` to `5.68e-14 µm` discrepancy; `SR05` SG06 hit `600s` synthetic timeout, resolved under `1800s` scientific cap; `SR01/04` historical `sd_train` catch)
  - Overall Run 30: `COMPLETE`
- Approved Governance: `D-028A–D-028L` (`docs/DECISIONS.md`).
- Scope & Budget Reconciliation (`D-028B`, `D-028C`, `D-028G`):
  - Roster: `8` frozen pipelines (`E01/B01 ML01__RP00__AU00`, `E05 ML01__RP05__AU02`, `E07 ML01__RP05__AU04`, `E10 ML01__RP02__AU04`, `E09 DL03__RP05__AU03`, `E06 HY03_SINGLE_RAW__RP00__AU04_UM01`, `B11 SG06__RP00__AU00`, `B09 FM03__RP00__AU00`) across `4` LOSO folds (`protocol_c_leave_one_series_out.csv`: `0: CMd_0.23_20mths`, `1: CMd_0.23_2mths`, `2: CMd_0.28_20mths`, `3: CMd_0.28_2mths`).
  - Actual operations: `32/32` slots `FINALIZATION_VERIFIED`, `28/28` fits started & returned, `4` primary FM03 contexts + `4` verification contexts (`8` total), `544` eval conditions, `2,597,328` verified predictions (`all_keys_unique=True`, `all_manwidth_exact=True`, `all_nonneg_clip_exact=True`), cumulative elapsed `15,168.004 s <= 43,200.0 s` cap, `0` retries.
- Key Scientific Findings (`D-028H`, `D-028I`):
  - **Pareto Frontier C (3 members, identical for both Observation-Pooled and Series-Balanced):**
    1. `ML01__RP00__AU00` (`E01/B01`): Obs-pooled Clean `15.4293 µm` / Corr `39.6281 µm` / Worst `129.8611 µm` (`P10_contrast_06`); Series-balanced Clean `18.9776 µm` / Corr `45.6192 µm`.
    2. `DL03__RP05__AU03` (`E09`): Obs-pooled Clean `16.6183 µm` / Corr `39.1888 µm` / Worst `135.7981 µm`; Series-balanced Clean `20.2149 µm` / Corr `44.9946 µm`.
    3. `HY03_SINGLE_RAW__RP00__AU04_UM01` (`E06`): Obs-pooled Clean `19.3126 µm` / Corr `24.5390 µm` / Worst `33.0489 µm` (`P08_bright_m40`); Series-balanced Clean `21.5912 µm` / Corr `27.8918 µm` / Best Worst-Series Clean `34.3626 µm`.
  - **Non-Pareto Pipelines:** `FM03__RP00__AU00` (`B09`) Obs-pooled Clean `15.9850 µm` / Corr `42.5109 µm` (dominated by `E01/B01`); `ML01__RP05__AU02` (`E05`) `20.5070 / 25.3167 µm`; `ML01__RP05__AU04` (`E07`) `21.4488 / 25.1777 µm`; `SG06__RP00__AU00` (`B11`) `24.6208 / 57.5919 µm` (Worst `209.3254 µm` on `P14_impulse_002`); `ML01__RP02__AU04` (`E10`) `26.2093 / 27.3272 µm` (lowest Worst-Condition MAE `30.1686 µm`).
  - **Generalization Gap (Matched 3-Fold & 5-Fold vs LOSO):** Clean MAE increased by `+0.37` to `+1.20 µm` vs 3-fold and `+0.59` to `+1.36 µm` vs 5-fold across all comparable pipelines, confirming modest, well-behaved cross-series generalization without catastrophic collapse.
- Verification & Deliverables: `env_unchanged=True` (`9/9`), protected files `100%` matched; `12` PNG+SVG figures & `17_M08B2_loso_generalization_and_robustness_analysis.ipynb` (+ `.html`) executed on `krkcmd-research-newpc`; `10` verified ZIPs in `for_review/` with `M08B2_SHA256SUMS.txt`; future Reference Track & `M08C` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-028L`) and await explicit researcher review before authorizing Reference Track (`RF03`/`RF04`/`RF05`), `M08C` cluster-aware statistical analysis, or `M09` manuscript finalization.

## EXP-028 — Milestone M08R-A: Original Reference Provenance Audit, Stored-Reference Descriptive Analysis, and Bounded Reproduction Readiness
- Date: 2026-12-04
- Run ID: `M08RA_20261204_081555_DESKTOP-CQB09OU`
- Parent Run: `M08B2_20261204_020217_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Approved Governance: `D-029A–D-029L` (`docs/DECISIONS.md`).
- Status:
  - Historical Closure: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (Run 30 preserved read-only; AI benchmark `M00–M08B2` formally closed with `13,246,128` accepted predictions)
  - Stored-Reference Analysis: `COMPLETE` (`19,098` exact observations, `0.0 µm` independent verification discrepancy)
  - `RF03` Technical Readiness: `READY_AS_QUALIFIED_PORT_CANDIDATE` (`SOURCE_CONFORMANT_PORT_CANDIDATE`; native Excel VBA runtime unavailable)
  - `RF04` Technical Readiness: `BLOCKED` (`BLOCKED_MATLAB_RUNTIME`; MATLAB & Deep Learning Toolbox unavailable)
  - `RF05` Technical Readiness: `SYNTHETIC_READY` / `PROCEDURE_REQUIRES_RESEARCHER_DECISION` (`param_count=70,113`, `max_reload_diff_um=0.000e+00`)
  - Overall Run 31: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- Provenance & Stored-Reference Findings (`D-029G`, `D-029H`):
  - Original sources verified: `CrackWidthAED_VBA.txt` (`11,414 B`), `CrackWidthDLM_Matlab.m` (`956 B`), `Crack_Multi_Intersection_ROI_ImagJ.txt` (`3,665 B`), `krknet.mat` (`267,805 B`, MATLAB 5.0 MCOS `SeriesNetwork`, Dec 27 2024), `krkCMd_table.csv` (`19,098 x 510`, SHA-256 `ccca7965...`).
  - AED `k=6` verified as temporal stack size (`Stage 0..5` per Gridline): `Stage 1..5` reuses `j_upper/j_lower` from `Stage 0`. Pixel calibration `25.4/6400*1000 = 3.96875 µm/px` confirmed (`MANwidth` & `AEDwidth` 100% on `3.96875 µm` grid; `DLMwidth` continuous `single`).
  - `RF04_STORED_DLMWIDTH`: `TRAINING_OVERLAP_DOCUMENTED` (Jakubowski & Tomczak 2024 trained/evaluated on the 19,098 dataset).
  - Observation-pooled stored metrics (`N=19,098`): `RF03_STORED_AEDWIDTH` MAE `34.0538 µm`, RMSE `55.9866 µm`, CCC `0.9136`, bias `-23.2443 µm`; `RF04_STORED_DLMWIDTH` MAE `13.8554 µm`, RMSE `27.1277 µm`, CCC `0.9811`, bias `-1.1581 µm`. Matched Protocol B top leakage-free AI `ML01__RP00__AU00` (`14.7992 µm`) is `+0.9438 µm` vs `RF04_STORED_DLMWIDTH` and `-19.2545 µm` vs `RF03_STORED_AEDWIDTH` (`OBSERVED_DESCRIPTIVE_DIFFERENCE`).
- Synthetic Readiness (`D-029I`): `14/14` fixture tests PASS; `5/5` registered synthetic jobs (`RR01–RR05`, `4.171 s <= 1,800.0 s` cumulative): `RR01` & `RR05` `FINALIZED`, `RR02/RR03/RR04` `BLOCKED`; `0` actual-data fits/inference, `0` retries.
- Deliverables & Verification: `15` PNG+SVG figures (+ `_data.csv`), executed Notebook 18 (`krkcmd-research-newpc`) + `.html`, `9/9` venvs unchanged, `13/13` existing protected files matched, `5` verified ZIPs in `for_review/` with `INTERNAL_SHA256_MANIFEST.csv` & `M08RA_SHA256SUMS.txt`. Future `M08R-B` & `M08C` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-029L`) and await explicit researcher authorization for `M08R-B` (`RF03`/`RF05`) and `M08C` statistical analysis.

## EXP-029 — Milestone M08R-B: Final Bounded Original Reference Reproduction, Controlled DLM Retraining, and Scientific Reference Track Closure
- Date: 2026-12-04
- Run ID: `M08RB_20261204_110854_DESKTOP-CQB09OU`
- Parent Run: `M08RA_20261204_081555_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Approved Governance: `D-030A–D-030L` (`docs/DECISIONS.md`).
- Status (Section 119):
  - Historical Matched-Analysis Correction: `COMPLETE_VERIFIED` (`22` unique approved Protocol B AI definitions = `420,156` CLEAN rows + `2` stored references; `10` complete 5-fold + separate `FM03` `4/5` common support `15,264` rows; `8` complete LOSO; `0` duplicates)
  - `RF03` (`RF03_AED_ORIGINAL_PORT_V2`): `CLEAN_REPRODUCTION_FAILED` (`18,725/19,098` exact integer pixel matches, `13` stacks `UNSUPPORTED_WORKSHEET_BOUNDARY`, `max_abs_discrepancy_um = 234.15625 µm > 0.0001 µm`; `P01–P16` halted per `D-030G`)
  - `RF04`: `HISTORICAL_STORED_REFERENCE_ONLY` (`0` new inference/fitting/conversion)
  - `RF05` (`RF05__RP00__AU00__FIXED50`): `BLOCKED_PROCEDURE_IDENTITY` (unresolved LR schedule conflict between `D-030I` `0.001..0.00001` and `M05C` constant `0.001`; blocked per Section 42 & Section 3)
  - Infrastructure: `COMPLETE_VERIFIED` (`7/7` integration tests PASS; `4/4` synthetic readiness jobs `RB-S01..RB-S04` `FINALIZATION_VERIFIED` in `8.077 s <= 1,200.0 s`)
  - Overall Run 32: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
  - Reference Track: `CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`
- Operation & Budget Reconciliation (`m08rb_scientific_budget.sqlite`):
  - Registered attempts: `4` (`RF03_SCI_ATTEMPT`, `RF05_F0..F2`); fits executed: `0`; evals executed: `1` (`RF03` CLEAN); generated predictions: `19,098` (all preserved as rejected/diagnostic evidence, `0` accepted); cumulative scientific time: `2.0 s <= 6,000.0 s`; `0` automatic retries.
- Verification & Deliverables:
  - Independent saved-prediction verification: `18,725` px match & `max_abs_discrepancy = 234.15625 µm` independently recomputed (`matches_controller_report = True`); `0.0 µm` metric discrepancy.
  - `6` PNG+SVG figures (+ `_data.csv`), executed Notebook 19 (`krkcmd-research-newpc`) + `.html`, `9/9` venvs unchanged, `14/14` protected files matched, `5` verified ZIPs in `for_review/` with `INTERNAL_SHA256_MANIFEST.csv` & `M08RB_SHA256SUMS.txt`.
  - Final proposed `M08C` statistical plan (`7` endpoint contrasts `C1a–C6`, `10,000` paired `Series+Image` cluster bootstrap) marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-030L`), formally close Reference Track, and await explicit researcher authorization for `M08C`.

## EXP-030 — Milestone M08C: Cluster-Aware Statistical Analysis, Conditional Uncertainty Estimation, Scientific Interpretation, and Final Analysis Closure
- Date: 2026-12-04
- Run ID: `M08C_20261204_121442_DESKTOP-CQB09OU`
- Parent Run: `M08RB_20261204_110854_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Approved Governance: `D-031A–D-031L` (`docs/DECISIONS.md`).
- Status (Section 113):
  - Historical Closure: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (Run 32 accepted; Reference Track `CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`; scientific model execution `M00–M08R-B` formally closed with `13,246,128` accepted outer AI predictions)
  - Prediction Evidence Identity: `COMPLETE_VERIFIED` (`7` pipelines x `3` folds x `17` conditions = `2,272,662` rows verified, `0` duplicates, `0` target mismatches)
  - Statistical Preflight: `COMPLETE_VERIFIED` (`7/7` fixture & negative tests PASS; `1.066e-14 µm` max point-estimate discrepancy)
  - Statistical Execution: `COMPLETE_SEVEN_ENDPOINT_FAMILY` (`20,000` draws = `10,000` Series-stratified + `10,000` unstratified, `PCG64`, `9.094 s <= 1,800.0 s` cumulative; `0` invalid primary draws; `138` unstratified draws omitted a Series -> `966` invalid secondary Series-balanced slots)
  - Independent Verification: `COMPLETE_VERIFIED` (`max_loop_discrepancy = 2.84e-14 µm`, `max_row_replay_discrepancy = 2.42e-14 µm <= 1e-9 µm`)
  - Overall Run 33: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- Primary Stratified Observation-Pooled Results (`N=10,000`, Marginal 95% & Bonferroni `0.05/7` 99.29% Percentile Intervals):
  - `C1a (E06-E01 CLEAN)`: `+4.1414 µm` | Marg `[3.0787, 5.2714]` | Bonf `[2.7167, 5.6726]` -> `ENTIRELY_ABOVE_ZERO`
  - `C1b (E06-E01 Mean Corr)`: `-14.5949 µm` | Marg `[-18.5755, -10.6339]` | Bonf `[-20.4747, -9.2579]` -> `ENTIRELY_BELOW_ZERO`
  - `C2 (E06-E07 Mean Corr)`: `+0.2946 µm` | Marg `[-0.4347, 0.9418]` | Bonf `[-0.7401, 1.1292]` -> `INCLUDES_ZERO`
  - `C3 (E05-E01 Mean Corr)`: `-14.9623 µm` | Marg `[-18.8227, -11.1195]` | Bonf `[-20.5678, -9.7718]` -> `ENTIRELY_BELOW_ZERO`
  - `C4 (E10-E07 Worst Cond)`: `-1.0027 µm` | Marg `[-2.2957, 0.8071]` | Bonf `[-2.8837, 1.3153]` -> `INCLUDES_ZERO`
  - `C5 (E09-E01 Mean Corr ZW)`: `-2.9109 µm` | Marg `[-3.9695, -1.9753]` | Bonf `[-4.4126, -1.7628]` -> `ENTIRELY_BELOW_ZERO`
  - `C6 (B09-E01 CLEAN)`: `+0.1596 µm` | Marg `[-0.2452, 0.5541]` | Bonf `[-0.3960, 0.7098]` -> `INCLUDES_ZERO`
- Deliverables & Caps: `0` new model fits/inference/predictions, `0` formal p-values/Holm/equivalence tests, `15` PNG+SVG figures (+ `_data.csv`), executed Notebook 20 (`krkcmd-research-newpc`) + `.html`, `9/9` venvs unchanged, `11/11` protected files matched, `5/5` verified ZIPs in `for_review/` with `INTERNAL_SHA256_MANIFEST.csv` & `M08C_SHA256SUMS.txt`. Final `M09` plans marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- Next: Stop cleanly (`D-031L`) and await explicit researcher authorization for `M09` consolidated reproducibility & manuscript finalization.

## EXP-031 — Milestone M09: Final Consolidated Scientific Reproducibility, Evidence Reconciliation, Publication Assets, and Bilingual Research Manuscripts
- Date: 2026-12-04
- Run ID: `M09_20261204_135127_DESKTOP-CQB09OU`
- Parent Run: `M08C_20261204_121442_DESKTOP-CQB09OU` (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`)
- Approved Governance: `D-032A–D-032L` (`docs/DECISIONS.md`).
- Execution Classification: `ANALYSIS_ONLY + DOCUMENTATION + LITERATURE_VERIFICATION + MANUSCRIPT_CREATION` (`0` new scientific model fits/inference/predictions/bootstrap draws/formal p-values; `51.297 s <= 7,200.0 s` Stages D–F reconstruction/replay).
- Status & Verification:
  - Run 33 Closure & Errata (`D-032A–C`): `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`M08C` accepted with documented errata: LOSO `C2` sign corrected `+0.294560 -> -0.638750 µm` obs-pooled / `-0.223129 µm` SB; 5-fold `FM03` vs `E01` common support `15,264` rows `C6 = +0.439580 µm`; LOSO `C5` SB corrected `-3.524037 µm`).
  - Master Prediction Allowlist & Provenance: `152` outer slots (`66` Primary 3-fold + `54` 5-fold + `32` LOSO) verified; `32/32` permanent model registry IDs documented in `M09_FINAL_32_MODEL_PARTICIPATION_REGISTER.csv` (`14` 3-fold, `6` 5-fold, `5` LOSO, `3` Reference Track).
  - Computational Reconstruction & Replay: `22` Protocol B pipelines, `11` 5-fold (`10` complete + `FM03` `4/5` folds), `8` LOSO pipelines, `2` stored historical references (`RF03` `34.053778 µm`, `RF04` `13.855390 µm`); `20,000` saved `M08C` draws replayed with `max_replay_disc_um = 3.55e-15 µm`. Integrated Pareto frontier: `["B01 / E01", "B02", "E03", "E04", "E06", "E05"]`.
  - Literature & Claim Verification: `38` verified references (`[1]–[38]`) in `krkCMd_references_v1.0.bib` / `.csl.json` / `M09_VERIFIED_BIBLIOGRAPHY_REGISTER.csv`; `6` headline claims verified against canonical CSVs.
  - Publication Assets & Notebook 21: `8` canonical tables (`T1–T8`), `11` high-resolution figures (`300 dpi` PNG + SVG + `_data.csv`), and executed `notebooks/21_M09_consolidated_reproducibility_and_scientific_results.ipynb` (`1,090,823` bytes) + `.html` (`1,342,812` bytes) on kernel `krkcmd-research-newpc`.
  - Bilingual Manuscripts & QA: `manuscript/final/krkCMd_paper_en_v1.0.docx` (`2,025,181` bytes, `121` paragraphs, `9` tables, `11` embedded figures, `38` refs) and `manuscript/final/krkCMd_paper_id_v1.0.docx` (`2,024,763` bytes, `121` paragraphs, `9` tables, `11` embedded figures, `38` refs), plus `M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md`, `M09_BILINGUAL_CONSISTENCY_REPORT.md`, and `M09_DOCUMENT_QA_REPORT.md`. Visual PDF rendering: `UNAVAILABLE` (`soffice`/`Word COM` absent).
  - Packaging & Protected Verification: `9/9` venvs unchanged (`0` diffs), `16/16` protected files unchanged (`0` diffs), `6/6` ZIPs in `for_review/` verified via `testzip()` + `INTERNAL_SHA256_MANIFEST.csv`, plus `M09_ARCHIVE_INTEGRITY_VERIFICATION.json` and `M09_SHA256SUMS.txt`.
  - Overall Run 34 (`M09`): `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.
- Next: Stop cleanly (`D-032L`), deliver `for_review/result_run_34_M09.md`, and await researcher review for manual metadata confirmation (`[Researcher Confirmation Required]`) and journal submission.

## EXP-032 — Milestone M09-R: Scientific Manuscript Correction, Canonical Evidence Reconciliation, and Publication Quality Review
- Date: 2026-12-04
- Run ID: `M09R_20261204_190524_DESKTOP-CQB09OU`
- Parent Run: `M09_20261204_135127_DESKTOP-CQB09OU` (Agent-reported `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`; Researcher reviewer disposition `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`; `v1.0` classified `MAJOR_REVISION_REQUIRED`)
- Approved Governance: `D-033A–D-033L` (`docs/DECISIONS.md`).
- Execution Classification: `EDITORIAL_CORRECTION + SCIENTIFIC_FACT_RECONCILIATION + LITERATURE_VERIFICATION + PUBLICATION_ASSET_CORRECTION + REPRODUCIBILITY_DOCUMENTATION` (`0` fits, `0` inference, `0` new predictions, `0` bootstrap draws, `0` formal tests, `0` env mods, `0` git commits/pushes).
- Critical & Major Corrections Completed (`16/16` in `M09R_V1_MANUSCRIPT_ERROR_INVENTORY.csv` -> `M09R_MANUSCRIPT_CORRECTION_REGISTER.csv`):
  - `FM03 / B09` corrected from `TabPFN` to `TabICLv2` (`[25]`); `RP02` corrected to per-profile `SNV` (`[38]`); `RP05` corrected to `Raw+SNV` concatenation (`1,002` features, no L2/derivative); `AU01–AU04` and `P01–P16` reconciled to frozen implementations (no blur in `AU02/AU04`).
  - `HY03 v1.1`: parallel standard convolutions (`k=3,7,15`, `dilation=1`), fixed `[250,8]` pooling buffer; `E06` = Single Raw `AU04_UM01` fixed `50` epochs (`63,169` params); `E11` = `V06` Dual Gated `AU04` fixed `100` epochs (`132,481` params).
  - Dataset features corrected to `x1–x501`; permanent registry ranges corrected (`ML01–07`, `DL01–05`, `FM01–04`, `SG01–06` with `SG06 = MultiROCKET-HYDRA`, `HY01–05`, `RF01–05`); 2D Pareto frontier (`raw CLEAN MAE` vs `raw Mean Corrupted MAE`); `E06` (`9.195%` neg) & `B11 SG06` (`11.111%` neg, `50.594 -> 48.667 µm`) reconciled.
  - All 7 `D-031H` statistical endpoints (`C1a–C6`) reconciled (`M09R_STATISTICAL_EDITORIAL_GATE.json` `PASS`); `C2` (`E06−E07` MeanCorr) LOSO reversal (`+0.2946 -> -0.6388 µm`), `FM03` 5-fold `G08` (`0.1241 > 0.10 µm`) & `15,264` common-support (`+0.4396` vs `+0.3560` vs `+0.1596 µm`), `HY03` 5-fold loader failures, `RF03` AED analytical failure, and `RF05` blocked procedure reconciled.
- Deliverables & QA:
  - Canonical Fact Register & Gate (`PASS`), `38` verified references (`33` local PDFs re-hashed, `5` bibliography corrections), `8` shared tables + `11` redesigned `300 dpi` PNG/SVG figures (`F1–F8` main + `SF1–SF3` supp) in `manuscript/final/v1.1/`.
  - `manuscript/final/v1.1/krkCMd_paper_en_v1.1.docx` (`1,188,354` bytes, `4,583` words, `9` tables, `8` embedded main figures, `38` refs) and `manuscript/final/v1.1/krkCMd_paper_id_v1.1.docx` (`1,187,916` bytes, `4,377` words, `9` tables, `8` embedded main figures, `38` refs), with full-width 1-column sections for wide tables. Visual PDF rendering: `UNAVAILABLE` (`soffice`/Word COM absent).
  - Reproducibility erratum (`Notebook 21`: `EXECUTED_WITH_PARTIAL_RECONSTRUCTION_COVERAGE`) and recursive AST source dependency register (`m09_analysis.py`, `m08c_cluster_statistics.py`, `m08c_intervals.py`).
  - `18/18` protected files unchanged (`0` diffs); `5/5` verified ZIPs in `for_review/` (`M09R_ARCHIVE_INTEGRITY_VERIFICATION.json`, `M09R_SHA256SUMS.txt`).
- Status: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`. Stop cleanly (`D-033L`) for final researcher review and metadata confirmation.
