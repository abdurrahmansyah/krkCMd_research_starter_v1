# Research Decisions

## D-001 — Research sequence (2026-11-20)
- Status: APPROVED
- Decision: Start with Ide 1 (model benchmark) + Ide 2 (synthetic robustness); consider Ide 4 only if initial results justify it.
- Rationale: CPU-friendly, reproducible, uses existing public tabular dataset, and avoids waiting for 38.6 GB images archive.
- Consequence: Ide 4 is gated; no implementation before review.

## D-002 — Primary target and features (verified)
- Status: APPROVED (2026-11-23)
- Target: MANwidth (float, 19,098 non-null observations, min 0.0, max 813.59 um).
- Features: exactly x1..x501 (all 501 numeric, intensities [0, 255], 0 missing values).
- DLMwidth and AEDwidth are external comparison baselines only, never model predictors.
- Consequence: Feature and target contract locked for model training.

## D-003 — Grouping key validation (verified)
- Status: APPROVED (2026-11-23)
- Confirmed group key: `Series + Image + Gridline` (excluding Stage).
- Evidence: Exactly 3,183 unique groups across 19,098 rows. Every single group has exactly 6 observations corresponding strictly to Stage 1 through Stage 6 (3,183 * 6 = 19,098).
- Rationale: Fully eliminates data leakage across repeated self-healing stages for identical crack locations.
- Consequence: GroupShuffleSplit / GroupKFold on `Series + Image + Gridline` is strictly mandatory for all model benchmarks.

## D-004 — Schema correction: Gridline instead of Grid (2026-11-23)
- Status: APPROVED
- Decision: Rename metadata field reference from `Grid` to `Gridline` across all code, configs, and documentation.
- Rationale: The raw dataset `krkCMd_table.csv` officially names this column `Gridline`. The starter template had a typographical discrepancy using `Grid`.
- Consequence: Aligned `baseline.yaml`, `AGENT.md`, `00_baseline_krkCMd.ipynb`, and `audit_dataset.py`.

## D-005 — Model Registry and Compatibility Assessment (2026-11-25)
- Status: EXPLORATORY (M01 COMPLETE; AWAITING IMPLEMENTATION APPROVAL)
- Context: Evaluated 32 candidate models across 6 paradigms for potential extension of Idea 1 (benchmark) and Idea 2 (robustness).
- Outcome: 8 models passed L0/L1 smoke testing in existing .venv; 12 static reviews completed; 7 conditional constraints identified; 5 custom designs cataloged.
- Strict Constraint: No model is approved for new experimental training until resource budgets, environment plans, and selection criteria receive explicit user authorization. Previous decisions D-001 through D-004 remain fully in force.

## D-006 — New Workstation Migration & Reproduction Environment Governance (2026-11-25)
- Status: PROPOSED (ADMINISTRATIVE; M01-R MIGRATION & M00 REPRODUCTION VERIFIED)
- Context: Project migrated to workstation `DESKTOP-CQB09OU` (Intel Core i9-10900KF, 127.92 GB RAM, Quadro RTX 6000 24 GB VRAM, 1,752.80 GB free C:).
- Administrative Record:
  - Python 3.11.9 (64-bit) installed with researcher authorization; copied `.venv` preserved as `.venv_old_pc_backup`; clean `.venv` rebuilt with exact historical package pins (`reports/runs/M01R_20261125_032229_DESKTOP-CQB09OU/requirements_baseline_new_pc.freeze.txt`).
  - Dedicated Jupyter kernel registered as `krkcmd-research-newpc` (`Python (krkCMd Research - New PC)`).
  - M00 baseline notebook reproduced identically in isolated workspace (`max_abs_diff <= 2.27e-13` µm across all 3,822 test predictions).
  - Updated environment budget proposal recorded in `reports/runs/M01R_20261125_032229_DESKTOP-CQB09OU/MODEL_ENVIRONMENT_PLAN_NEW_PC.md`.
- Strict Constraint: D-001 through D-004 and exploratory D-005 remain unmodified. No M01.1 edits, M02 environment installations, L2 tests, or new model training are authorized without separate researcher approval.

## D-007 — M02A & M02B Isolated Environment Provisioning Governance (2026-11-25)
- Status: ADMINISTRATIVE (RECORDED; ZERO MODELS APPROVED FOR REAL TRAINING)
- Context: Provisioned `.venv-boost` (`krkcmd-boost`), `.venv-signal-cpu` (`krkcmd-signal-cpu`), `.venv-deep` (`krkcmd-deep`), `.venv-signal-tf` (`krkcmd-signal-tf`), and `.venv-signal-hydra` (`krkcmd-signal-hydra`) while preserving frozen `.venv` (`krkcmd-research-newpc`).
- Administrative Record:
  - Deprecated legacy hardcoded `scripts/check_model_compatibility.py` in favor of registry-driven `scripts/build_compatibility_matrix.py` reading `configs/model_registry.yaml`.
  - Enforced GiB-consistent subprocess watchdog in `scripts/resource_policy.py` (64 GiB RAM cap, 20 GiB VRAM cap, 16 GiB RAM reserve, 2.5 GiB VRAM reserve, log-file stdout/stderr, process-tree termination).
- Strict Constraint: D-001 through D-004 remain unchanged; 0/32 candidates are `APPROVED` for actual krkCMd experiments.

## D-008 — M02C Foundation Model & Deferred Recovery Governance (2026-11-26)
- Status: ADMINISTRATIVE (RECORDED; ZERO MODELS APPROVED FOR REAL TRAINING)
- Context: Provisioned `.venv-foundation` (`krkcmd-foundation`) and `.venv-tabr` (`krkcmd-tabr`); recovered `DL04`, `RF05` (with train-only zero-center + `pi2mi`), and `SG06` (`1,800s` cap) through L2C; validated `FM03` & `FM04` through L2B; recorded `FM01` & `FM02` as `BLOCKED_LICENSE` pending researcher PriorLabs license acceptance.
- Strict Constraint: D-001 through D-004 remain unchanged; 0/32 candidates are `APPROVED` for actual krkCMd experiments.

## D-009 — M03 Scientific Evaluation Protocol & Foundation Closure Governance (2026-11-26)
- Status: PROPOSED (AWAITING RESEARCHER APPROVAL FOR M04; ZERO REAL TRAINING EXECUTED)
- Context: Closed synthetic L2C readiness for `FM03` (`TabICLv2` with `offload_mode="cpu"`, `52.719 s`) and `FM04` (`TabDPT`, `2,361.703 s`); audited `19,098` rows (`4,900` zero-width observations, `36` `Series + Image` groups); proposed leakage-free `Protocol B` (3-fold primary, 5-fold sensitivity) and `Protocol C` (LOSO) alongside historical `Protocol A`; prohibited global `MAPE` as a primary metric; defined statistical, robustness, HPO, and reference reproduction (`RF03` `k=6`, `RF04` `krknet.mat`, `RF05` Table 3) protocols.
- Strict Constraint: D-001 through D-004 remain unchanged; all 8 `.venv*` environments remain unmodified; `0/32` candidates are `APPROVED` until explicit researcher sign-off on `M03_EVALUATION_PROTOCOL.md` and `M04_EXECUTION_PLAN.md`.

## D-009A — Protocol A Legacy Exploratory Benchmark (2026-11-26)
- Status: APPROVED BY RESEARCHER (M04A screening only; historical test partition remains sealed)
- Decision: Protocol A is designated as the legacy exploratory benchmark. Initial screening (M04A) must use the historical `train` (12,216 rows / 2,036 groups) and `validation` (3,060 rows / 510 groups) partitions only; `test` (3,822 rows / 637 groups) remains excluded.

## D-009B — Protocol B Three-Fold Series + Image Primary Internal Evaluation (2026-11-26)
- Status: APPROVED BY RESEARCHER (Methodological protocol approved; execution deferred beyond M04A)
- Decision: Three-fold `Series + Image` grouped evaluation (`max_folds_per_image_group = 1`) is approved as the primary stricter internal evaluation protocol for subsequent phases.

## D-009C — Five-Fold Series + Image Sensitivity Analysis (2026-11-26)
- Status: APPROVED BY RESEARCHER (Methodological protocol approved; execution deferred beyond M04A)
- Decision: Five-fold `Series + Image` sensitivity analysis is restricted to selected finalists.

## D-009D — Protocol C Leave-One-Series-Out (LOSO) Evaluation (2026-11-26)
- Status: APPROVED BY RESEARCHER (Methodological protocol approved; execution deferred beyond M04A)
- Decision: Protocol C Leave-One-Series-Out evaluation is approved for finalists and representative model families; full domain adaptation remains deferred.

## D-009E — Initial Screening Model Roster & Registry Preservation (2026-11-26)
- Status: APPROVED BY RESEARCHER (M04A screening scope: 23 candidates)
- Decision: Twenty-three initial screening candidates (`ML01–ML07`, `DL01–DL05`, `FM03`, `FM04`, `SG01–SG06`, `RF01`, `RF02`, `RF05`) are approved for M04A clean-data screening. All 32 registered candidate IDs (`FM01`, `FM02`, `RF03`, `RF04`, `HY01–HY05` retained) remain preserved in `configs/model_registry.yaml`.

## D-009F — Primary & Tie-Break Validation Metrics (2026-11-26)
- Status: APPROVED BY RESEARCHER
- Decision: Primary metric is **MAE** (µm), followed by **RMSE** (µm) and **Lin's CCC** as secondary tie-break criteria. Global MAPE remains prohibited due to 4,900 zero-width observations.

## D-009G — Hyperparameter Optimization Deferral (2026-11-26)
- Status: APPROVED BY RESEARCHER
- Decision: Hyperparameter optimization (HPO) is deferred to M05. No HPO is permitted during M04 screening; prespecified `scientific_v1` configurations must be used.

## D-009H — Separate Reference Reproduction Track (2026-11-26)
- Status: APPROVED BY RESEARCHER
- Decision: Original AED (`RF03`) and pretrained DLM (`RF04`) exact reproductions shall proceed separately and shall not block initial M04A model screening.

## D-009I — Dual Prediction Policy (Raw & Nonnegative-Clipped) (2026-11-26)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve raw predictions (`y_pred_raw_um`) and nonnegative-clipped predictions (`y_pred_nonnegative_um = max(0, y_pred_raw_um)`) separately. Raw validation MAE is used as the primary screening ranking implementation, with clipped metrics reported separately.

## D-009J — Comparative Robustness Sequence (2026-11-26)
- Status: APPROVED BY RESEARCHER (Execution deferred until after screening and tuning)
- Decision: Full comparative robustness experiments shall follow screening and tuning; no actual-data corruption sweeps are executed in M04A.

## D-010A — M04B Scientific Recovery for SG02 and SG03 (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize one recovery attempt each for `SG02` (`ResNet-1D`) and `SG03` (`InceptionTime`, `n_regressors=1` single-member) with a maximum timeout of `10,800` seconds per model, preserving the exact `scientific_v1` configuration, implementation, and CPU-only TensorFlow/Keras backend.

## D-010B — M04B TabDPT Recovery (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize one recovery attempt for `FM04` (`TabDPT`) with a maximum timeout of `7,200` seconds, preserving the last valid M04A configuration (`context_size=2048`, `n_ensembles=8`, `batch_size=128`, `context_reduction=retrieval`, `feature_reduction=pca`, `use_flash=false`, `compile=false`).

## D-010C — Exploratory Paired Image-Cluster Bootstrap (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize exploratory paired `Series + Image` cluster bootstrap with 95% confidence intervals using existing M04A and successfully recovered M04B Protocol A validation predictions. All statistical conclusions remain strictly exploratory.

## D-010D — Screening Closure Without HPO or Outer Evaluation (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: M04B closes initial Protocol A screening and prepares a proposed finalist shortlist and M05 HPO plan without executing HPO, actual-data robustness sweeps, or Protocol B/C outer evaluation.

## D-010E — Raw Validation MAE Ranking Policy (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Raw validation MAE (`y_pred_raw_um`) is the primary screening ranking criterion (tie-broken by raw RMSE and Lin's CCC); nonnegative-clipped prediction metrics (`y_pred_nonnegative_um = max(0, y_pred_raw_um)`) must be reported separately.

## D-011A — M05 Balanced Optimization Roster (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize HPO or discrete foundation inference configuration optimization for nine candidates (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `FM03`, `SG06`), with three fixed scientific anchors (`RF05`, `RF02`, `RF01`). All 32 registered model IDs remain preserved.

## D-011B — M05 Three-Fold Inner Cross-Validation (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Use three-fold `Series + Image` grouped cross-validation exclusively within the historical Protocol A training partition (`12,216` rows). Historical validation (`3,060` rows) and historical test (`3,822` rows) must not contribute to the HPO objective.

## D-011C — M05 Neural Refit Policy (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Determine the best training epoch using a permitted group-aware early-stopping subset, then reinitialize and refit on the complete authorized training membership where supported by the actual implementation.

## D-011D — M05 Optimization Objective & Tie-Breaks (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Minimize pooled out-of-fold raw MAE (`y_pred_raw_um`). Use pooled raw RMSE and Lin's CCC as secondary tie-break criteria. Preserve nonnegative-clipped prediction metrics separately.

## D-011E — M05 Optimization Method (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Use Optuna TPE with `seed=42` for suitable search spaces (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `SG06`), and discrete inference configuration search for `FM03` (`TabICLv2`). No gradient-based fine-tuning of foundation checkpoint weights.

## D-011F — M05 Compute Budget & Trial Caps (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Maximum `95` trials across the nine candidates (`ML01`: 15, `ML02`: 10, `ML04`: 15, `ML05`: 15, `ML06`: 15, `DL02`: 8, `DL03`: 10, `FM03`: 3, `SG06`: 4), including `scientific_v1` as 1 baseline trial per model. Enforce a cumulative HPO worker wall-clock budget of `43,200` seconds (12 hours) with no automatic budget extension.

## D-011G — M05 Baseline Configuration Inclusion (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Evaluate `scientific_v1` using the exact same inner folds as optimization trials and include it as the initial comparison configuration.

## D-011H — M05 Post-HPO Evaluation & Freeze (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Freeze selected configurations before accessing Protocol A validation (`3,060` rows) for post-HPO evaluation. Refit on permitted training observations and evaluate Protocol A validation once per selected configuration; no retuning based on validation results.

## D-011I — M05 Deferred Model Policy (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Deferred candidates (`ML03`, `ML07`, `DL01`, `DL04`, `DL05`, `FM04`, `SG01–SG05`) do not receive HPO in M05; preserve their registry IDs, technical evidence, and M04B screening results.

## D-011J — M05 Stop Gate (2026-11-27)
- Status: APPROVED BY RESEARCHER
- Decision: Do not execute Protocol B outer evaluation, five-fold sensitivity, LOSO, full robustness experiments, custom `HY01–HY05` development, or Reference Track (`RF03`, `RF04`). Stop after M05 and await researcher review.

## D-012A — Isolated Optuna Controller Environment (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize creation of a new isolated environment `.venv-hpo` with `optuna==5.1.0` and validated required dependencies (`PyYAML==6.0.4`). All eight existing validated `.venv*` environments must remain unchanged.

## D-012B — Technical-Failure Reconciliation (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Initial failed Run 13 launches may be excluded from scientific trial-slot consumption only when individual evidence proves termination occurred before any estimator/preprocessing fitting, training, inference, or objective calculation (`PRE_FIT_TECHNICAL_FAILURE_EXEMPT`). All worker time remains charged to the `43,200`-second HPO worker budget.

## D-012C — RF05 Numerical Recovery (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize numerical diagnostics and exactly one controlled retry of `RF05` fold 2 preserving the exact scientific configuration, architecture, SGD optimizer, learning rate, momentum, normalization, `pi2mi` scaling, seed, and memberships.

## D-012D — RealMLP Fixed-Epoch Training Procedure (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve `REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS` (`use_early_stopping=False`, `val_fraction=0.0`), selecting `n_epochs` through approved HPO without random row-level validation.

## D-012E — Optuna Implementation Policy (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Import existing valid `scientific_v1` baseline results into persistent SQLite Optuna studies using `TPESampler(seed=42, n_startup_trials=3)`, `NopPruner`, and no automatic scientific retries.

## D-012F — M05 Continuation & Scientific Closure (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Continue M05 from the Run 13 checkpoint without repeating the 11 complete optimization trials or 2 complete fixed anchors; upon completion or budget exhaustion, freeze selected configurations, perform final refit on Protocol A `train` (`12,216` rows), and execute one post-HPO validation on `3,060` rows (`D-011`).

## D-013A — M05C Closure Acceptance (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the scientific results of M05C without repeating HPO. Complete missing source snapshots, configuration fingerprint reconciliation, and reproducibility documentation during M06 corrective preflight.

## D-013B — M06 Robustness Development Protocol (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Use historical Protocol A validation (`3,060` rows) for exploratory comparative robustness. Historical test (`3,822` rows) remains locked. Protocol B and LOSO remain deferred until method development is complete.

## D-013C — M06 Comparative Robustness Roster (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Use the 12 frozen M05C models (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `FM03`, `SG06`, `RF01`, `RF02`, `RF05`) plus 3 M04B fixed-configuration comparators (`DL04` TabR, `DL05` TabM, `SG04` LITETime) retaining their existing M04B scientific configurations and procedures. Preserve all 32 registered model IDs.

## D-013D — TabDPT Targeted Evaluation (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Include `FM04` TabDPT using a prespecified targeted perturbation subset fixed before actual-data robustness execution (`P02_bright_p20`, `P03_contrast_08`, `P06_gnoise_10`, `P16_combined`, plus `CLEAN`). Report TabDPT separately from the aggregate 16-condition full-sweep ranking.

## D-013E — M06 Perturbation Protocol (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Use exactly the 16 registered perturbation conditions across nine families established in M03 (`P01`–`P16`, `seed=42`, intensity bounds `[0, 255]`, length `501`), verifying exact parameters, units, seeds, implementation behavior, and label-preservation assumptions.

## D-013F — M06 Model Artifact Readiness (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Before the corruption sweep, verify actual fitted model artifacts, model reload, preprocessing state, target transformations, foundation context reconstruction, clean-prediction parity, and configuration/artifact fingerprints without altering frozen configurations.

## D-013G — M06 Robustness Metrics (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Use raw MAE (`y_pred_raw_um`) as the primary predictive metric. Report absolute and relative MAE degradation, mean corrupted MAE, worst-condition MAE, Lin's CCC, analytical tolerance retention, prediction consistency, and resource usage; report nonnegative-clipped metrics (`y_pred_nonnegative_um = max(0, y_pred_raw_um)`) separately.

## D-013H — M06 Reference Track Policy (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: `RF03` original AED and `RF04` pretrained original DLM remain a separate Reference Track and do not block M06. Historical `AEDwidth` and `DLMwidth` are clean-input historical references only; do not fabricate their predictions under corrupted input conditions.

## D-013I — M06 Stop Gate (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Restrict M06 to comparative robustness evaluation. Do not execute additional HPO, robustness augmentation training, `HY01–HY05` development, Protocol B outer evaluation, five-fold sensitivity evaluation, LOSO, or original AED/DLM reproduction. Stop after M06 and await researcher review before M07.

## D-014A — M06 Partial Evidence Acceptance (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the 13 complete robustness models and 676,260 valid predictions produced during M06 (`M06_20261130_182450_DESKTOP-CQB09OU`). Do not repeat any completed model-condition pair.

## D-014B — DL02 Controlled Artifact Recovery (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize one exact-procedure recovery refit of `DL02` FT-Transformer preserving the frozen M05C configuration, random seed, training/inner-validation memberships, epoch-selection and full-training refit procedure, backend, preprocessing, and target transformation, persisting actual fitted weights and preprocessing state.

## D-014C — RF05 Controlled Artifact Recovery (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize one exact-procedure recovery refit of `RF05` DLM architecture-based retraining preserving the frozen M05C configuration, SGD optimizer, learning rate, momentum, scaling, `pi2mi` target conversion, architecture, random seed, backend, and training membership, persisting actual fitted weights and preprocessing state.

## D-014D — Recovered Artifact Identity Policy (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Verify clean-prediction parity against historical M05C predictions. If a recovered artifact falls outside the approved parity tolerance, preserve it as a distinct fitted artifact with its actual provenance, do not claim it is the original M05C artifact, do not include it in the accepted M06 full-sweep ranking, and do not execute its corruption sweep without additional researcher approval.

## D-014E — TabDPT Parity Recovery (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Audit `FM04` source, checkpoint, labeled context, RNG, retrieval, batch handling, native preprocessing, and backend; authorize one controlled clean-validation retry using the identical scientific configuration. If clean parity fails again, preserve `BLOCKED_CLEAN_PARITY` with no automatic retries.

## D-014F — Missing-Condition Robustness Closure (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Execute only missing M06 conditions for `DL02`, `RF05`, and `FM04` (`P02_bright_p20`, `P03_contrast_08`, `P06_gnoise_10`, `P16_combined` for `FM04`) that successfully pass the required readiness and clean-parity gates, using identical M06 evaluation data and condition fingerprints.

## D-014G — Reproducibility Corrective Closure (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Complete actual inference, metric aggregation, resource records, and source provenance; correct documentation to reflect `796` zero-width and `2,264` positive-width validation observations; and verify exact `DL04` TabR historical training membership using actual `source_row_id` evidence.

## D-014H — M06B Stop Gate (2026-11-30)
- Status: APPROVED BY RESEARCHER
- Decision: Do not perform HPO, robustness augmentation training, `HY01–HY05` development, Protocol B outer evaluation, five-fold sensitivity evaluation, LOSO, additional inferential statistical testing, or Reference Track execution. Stop after M06B and await researcher review before M07.

## D-015A — M06B Bounded Closure (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept 13 complete full-sweep models and 676,260 inherited predictions as the accepted partial comparative robustness benchmark. Close bounded M06B recovery; do not execute M06C.

## D-015B — Recovery Protocol Deviation Record (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Record the epoch-selection membership discrepancy between historical M05C (`10,212` train / `2,004` ES) and M06B recovery (`8,160` train / `4,056` ES). Preserve recovered `DL02` and `RF05` artifacts and diagnostic predictions separately; do not repeat recovery.

## D-015C — Deferred Recovery Candidates (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Defer `DL02`, `RF05`, and `FM04` while preserving their permanent model IDs, historical results, recovered artifacts, and diagnostic evidence. Any new actual-data evaluation requires separate approval.

## D-015D — Corrective Documentation and Persistence (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Complete missing source evidence (`src/evaluation/m06b_neural_recovery.py`) and historical provenance/resource-limitation documentation during M07A preflight. Require actual fitted-state persistence and reload verification for newly trained models.

## D-015E — Controlled Representation Roster (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Approve exactly six representations: `RP00` (raw), `RP01` (per-profile mean centering), `RP02` (SNV), `RP03` (first spatial derivative), `RP04` (Gaussian-smoothed derivative), and `RP05` (raw + SNV, 1,002 features). Freeze exact parameters and boundary conventions before actual-data execution.

## D-015F — M07A Model Roster (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use `ML01` (Extra Trees), `ML05` (LightGBM), `ML06` (CatBoost), and `DL03` (RealMLP) with frozen M05C hyperparameters and no additional HPO. Preserve all 32 permanent model IDs.

## D-015G — M07A Grouped Development Protocol (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the existing three-fold `Series + Image` grouped inner CV manifest inside the `12,216` Protocol A training observations. Matched `RP00` baseline is mandatory; historical Protocol A validation must not be used to select preprocessing.

## D-015H — M07A Robustness Evaluation Scope (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Evaluate `CLEAN` and all 16 registered corruption conditions (`P01`–`P16`), applying corruption to original held-out brightness profiles before representation preprocessing while preserving `MANwidth` and shared condition fingerprints.

## D-015I — M07A Enhancement Objectives (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use two separate primary development objectives: pooled OOF raw clean MAE and pooled OOF mean corrupted raw MAE, analyzed via Pareto dominance without arbitrary composite weighting.

## D-015J — M07A Compute Scope and Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Maximum 24 model-representation combinations and 72 grouped inner-fold fitting procedures. Do not conduct augmentation training, custom CNN development, stacking, additional HPO, final full-training refit, Protocol A validation evaluation, Protocol B/C, or Reference Track execution. Stop after M07A and await researcher review before M07B.

## D-016A — M07A Scientific Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept all 24 complete M07A model-representation variants, 72 grouped fitting procedures, 1,224 fold-condition evaluations, and 4,984,128 prediction rows as controlled exploratory development evidence without repeating M07A.

## D-016B — M07A Reproducibility Corrective Preflight (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Complete missing M07A execution source snapshots (`src/features/m07a_representations.py` and full dependency chain), resource reporting limitations, and a versioned erratum correcting `DL03__RP04` worst-condition ID from `P10_contrast_06` to `P06_gnoise_10` (`104.22 µm`).

## D-016C — M07B Candidate Roster (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use `ML01` (Extra Trees), `ML05` (LightGBM), and `DL03` (RealMLP) across 8 inherited `AU00` pipelines (`RP00`/`RP02`/`RP05` for `ML01` & `DL03`; `RP00`/`RP05` for `ML05`) and 17 new augmented variants. Preserve all 32 permanent model IDs.

## D-016D — M07B Augmentation Registry (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Approve `AU00` (None), `AU01` (`b ~ U(-40, 40)`), `AU02` (`a ~ U(0.6, 1.4)`), `AU03` (`sigma ~ U(0, 10)`), and `AU04` (mixed `a, b, sigma` in order contrast -> brightness -> noise -> single `[0, 255]` clip).

## D-016E — M07B Training Expansion Policy (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve every original clean fitting observation and add exactly one augmented copy per original fitting row (`MANwidth` unchanged, augmentation applied before representation preprocessing, base `seed=42`).

## D-016F — M07B Matched Augmentation Protocol (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the existing 3-fold `Series + Image` M05 inner CV, frozen M05C hyperparameters, frozen M07A representation contracts, actual fitted-state persistence, and `DL03` fixed `140` epochs (`REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS`). No HPO or held-out early stopping.

## D-016G — M07B Baseline and Evaluation Reuse (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Reuse M07A `AU00` prediction evidence (1,661,376 rows) and the 51 canonical M07A fold-condition evaluation matrices without repeating valid `AU00` inference.

## D-016H — M07B Enhancement Objectives (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use separate primary objectives: pooled raw OOF clean MAE and pooled raw OOF mean corrupted MAE, with secondary zero-width (`3,167`), tolerance retention, CCC, resource usage, and multi-frontier Pareto analysis without composite weighting.

## D-016I — M07B Compute Scope (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Maximum 17 new augmented variants, 51 primary grouped fitting procedures, 867 fold-condition evaluations, and 3,530,424 additional prediction rows.

## D-016J — M07B Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Do not execute custom CNN, stacking, `HY01–HY05`, additional HPO, clean-duplication controls, final full-training refit, historical val/test evaluation, Protocol B/C, or Reference Track. Stop after M07B and await researcher review before M07C/M07D.

## D-017A — M07B Numerical Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the 17 complete augmented variants, 51 reported completed grouped fitting procedures, 867 reported completed fold-condition evaluations, 3,530,424 new prediction rows, and verified numerical metrics derived from saved predictions as exploratory development evidence. Do not repeat scientific execution.

## D-017B — Augmentation Documentation Correction (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Correct the M07B scientific report to use `AU01` (brightness), `AU02` (contrast), `AU03` (Gaussian noise), and `AU04` (mixed brightness, contrast, and Gaussian noise). Preserve the original erroneous report, create a versioned erratum and corrected report, and verify from actual execution evidence whether the discrepancy is documentation-only or a material protocol deviation.

## D-017C — Historical Representation Provenance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Reclassify `src/features/m07a_representations.py` as `CURRENT_SOURCE_MATCHES_HISTORICAL_HASH` provided its actual SHA-256 matches the historical frozen representation register. Preserve unresolved historical provenance classifications for other sources whose execution identity cannot be established.

## D-017D — Corrective Evidence Collection (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Execute Run 19 `M07B-R` as a read-only corrective closure collecting frozen registers, execution manifests, augmentation fingerprints, expanded memberships, `AU00` references, historical logs, artifact inventories, reload evidence, resource records, and source snapshots without running scientific fitting or inference.

## D-017E — Independent Identity Verification (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Verify the 12 existing augmentation matrices, expanded fitting memberships, target preservation, and all 51 existing evaluation matrices, their fingerprints, and exact `source_row_id` ordering without performing scientific fitting or inference.

## D-017F — Complete Source and Archive Coverage (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Complete actual M07A/M07B execution dependency coverage including source hashes, archive-relative paths, and internal SHA-256 manifests without claiming historical execution identity without supporting evidence.

## D-017G — Historical Procedure Limitations (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Document weak historical baseline identity gate, weak historical attempt-resume gate, missing resource records, incomplete artifact provenance, training-exposure confounding, and other audit-identified limitations without fabricating logs or replacing scientific results.

## D-017H — Future Custom-Model Direction (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Approve `HY03` Dual-Stream Multiscale CNN as the priority architecture-design direction for M07C. Preserve `HY01`, `HY02`, `HY04`, and `HY05` as registered inactive candidates. The six proposed `HY03` variants are a planning roster only; no executable implementation or training is authorized.

## D-017I — M07C Design Preparation (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize document-level preparation of exact `HY03` architecture specification, tensor-shape analysis, parameter-count analysis, training contract, persistence contract, evaluation design, bounded compute plan, and researcher approval requirements. Do not implement or train `HY03` during `M07B-R`.

## D-017J — M07B-R Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Do not execute HPO, scientific retraining, repeated scientific inference, new reload-probe inference, custom model implementation or training, historical val/test evaluation, Protocol B, five-fold sensitivity, LOSO, Reference Track, or additional statistical experiments. Stop after corrective closure and `HY03` design preparation, and await explicit researcher approval for M07C implementation and execution.

## D-018A — M07B-R Corrective Closure Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept Run 19 (`M07BR_20261201_150550_DESKTOP-CQB09OU`) as `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`. Preserve all accepted M07A and M07B numerical evidence without repeating historical training or inference.

## D-018B — M07C Corrective Preflight (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Correct Run 19 configuration reconciliation using proper nested M05C and M07B schemas, and reconcile historical evidence inventory (30/32 available, 2 missing), missing `runner_status`, reload provenance limitations, and evidence-derived preflight statuses without modifying historical artifacts.

## D-018C — HY03 Implementation Authorization (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize executable implementation of `HY03` Dual-Stream Multiscale CNN using the exact approved common spatial branch (kernels 3, 7, 15; MaxPool1D; AdaptiveAvgPool1D(8); 64-D embeddings), independent branch parameters, concatenation fusion, and feature-wise gated fusion while preserving all 32 permanent model IDs.

## D-018D — Six-Variant Scientific Roster (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize exactly `HY03-V01` (Raw single, `AU00`), `HY03-V02` (Raw single, `AU04`), `HY03-V03` (SNV single, `AU04`), `HY03-V04` (Dual concat, `AU00`), `HY03-V05` (Dual concat, `AU04`), and `HY03-V06` (Dual gated, `AU04`). Do not activate `HY01`, `HY02`, `HY04`, or `HY05`.

## D-018E — Frozen Training Configuration (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize PyTorch in `.venv-deep`, CUDA, FP32, `AdamW(lr=0.001, weight_decay=0.0001, betas=(0.9, 0.999), eps=1e-8)`, constant LR, `batch_size=128`, fixed `100` epochs, no early stopping, no gradient clipping, `seed=42`, and MSE on training-standardized targets.

## D-018F — Explicit Implementation Defaults (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize PyTorch-equivalent Kaiming uniform initialization (`a=sqrt(5)`, `fan_in`, `leaky_relu`), fan-in uniform bias, exact GELU, no dropout, no BatchNorm, strict deterministic algorithms, dedicated DataLoader RNG, `drop_last=False`, `num_workers=0`, float64 training-only target stats (`ddof=0`, scale floor `1e-8`).

## D-018G — Synthetic Readiness Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize bounded synthetic construction, forward/backward, finite loss/gradient/parameter, tensor-shape, parameter-count, CUDA determinism, GPU resource profiling, persistence, and reload parity verification without touching actual held-out data.

## D-018H — Grouped Development and Data Reuse (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the existing M05 3-fold `Series + Image` inner CV (`12,216` rows), original fitting profiles for `AU00`, verified existing `AU04` matrices, and 51 canonical M07A evaluation matrices with exact `source_row_id` order assertions. Keep Protocol A validation and test isolated.

## D-018I — Persistence and Acceptance Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Require full `state_dict`, buffers, target stats, fingerprints, reload parity `<= 1e-5 µm`, scientific inference from the reloaded artifact, worker/runner/watchdog verification, and an atomic 16-point scientific acceptance gate.

## D-018J — Scientific Metrics and Comparisons (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Keep pooled raw OOF clean MAE and mean pooled raw OOF corrupted MAE across 16 conditions separate without composite weighting, alongside secondary reliability/agreement/resource metrics and read-only M07A/M07B anchor Pareto comparisons.

## D-018K — Bounded Compute Authorization (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize at most `18` primary fitting procedures, `306` fold-condition evaluations, `1,246,032` new prediction rows, `18` fitted artifacts, `1,800 s` per attempt, and `32,400 s` cumulative attempt time, subject to mandatory synthetic profiling with no automatic retries or budget extensions.

## D-018L — M07C Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Do not execute HPO, new augmentation generation, M07D ablations, `HY01/02/04/05`, stacking, zero-aware loss, final refit, historical val/test evaluation, Protocol B/C, or Reference Track. Stop after M07C and await explicit researcher review before M07D.

## D-019A — Run 20 Blocked Checkpoint Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept Run 20 (`M07C_20261201_154448_DESKTOP-CQB09OU`) as `BLOCKED_DETERMINISM`. Preserve Stage A–D evidence and zero scientific fitting count.

## D-019B — Deterministic Equivalent Pooling (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Replace native `AdaptiveAvgPool1d(8)` on length `250` with a mathematically equivalent fixed non-trainable `250 x 8` matrix (`torch.matmul`, persistent registered buffer, exact adaptive window semantics).

## D-019C — Pooling Equivalence Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Require synthetic forward and gradient equivalence against original adaptive pooling semantics within frozen tolerances: CPU float64 (`rtol=1e-10, atol=1e-12`) and CUDA FP32 (`rtol=1e-5, atol=1e-6`).

## D-019D — Strict Determinism Preservation (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve CUDA FP32 and `torch.use_deterministic_algorithms(True, warn_only=False)`. Do not authorize `AvgPool1d(31, 31)`, `warn_only=True`, AMP, TF32, scientific CPU fallback, or environment changes.

## D-019E — Architecture Identity Amendment (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Create versioned `HY03_v1.1_DeterministicEquivalentPooling` preserving all 6 `HY03` variants, trainable parameter counts (`61,056 / 63,169 / 126,273 / 132,481`), and all 32 permanent model IDs.

## D-019F — Corrective Implementation Closure (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Remove silent CPU fallback, preserve Run 20 initialization RNG semantics, and replace hard-coded resource feasibility conclusions with evidence-derived statuses.

## D-019G — Bounded Synthetic Recovery (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize one bounded synthetic recovery cycle covering pooling equivalence, tensor shapes, parameter/buffer counts, finite optimization, repeated deterministic fingerprints, persistence, and `<= 1e-5 µm` reload parity.

## D-019H — Representative Resource Profiling (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Profile the actual DataLoader-backed training path and non-training overheads on CUDA rather than using GPU-resident batches or an assumed fixed 15-second overhead.

## D-019I — Scientific Execution Infrastructure (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Complete isolated training/inference workers, `resource_policy.py` watchdog integration, persistent budget ledger, atomic 16-point acceptance gate, and source dependency closure before actual-data fitting.

## D-019J — Conditional Scientific Continuation (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: After all critical gates pass, execute the 6 approved `HY03` variants on the M05 3-fold inner CV, 3 verified `AU04` matrices, and 51 canonical M07A evaluation matrices using D-018 metrics.

## D-019K — Remaining Compute Authorization (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the unconsumed D-018K budget (`18` primary fits, `306` evals, `1,246,032` rows, `18` artifacts, `1,800 s` per attempt, `32,400 s` cumulative) with no automatic retry or extension.

## D-019L — M07C-R Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: If recovery or resource gates fail, stop affected work; if continuation succeeds, stop for M07D review without executing M07D ablations, `HY01/02/04/05`, HPO, refit, Protocol B/C, or Reference Track.

## D-020A — M07C-R Numerical Scientific Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the 6 complete HY03 variants, 18 grouped fitting procedures, 306 evaluations, and 1,246,032 verified prediction rows as `ACCEPTED_EXPLORATORY_NUMERICAL_EVIDENCE`. Do not repeat M07C-R fitting or inference.

## D-020B — Deterministic Pooling Recovery Acceptance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept `HY03_v1.1_DeterministicEquivalentPooling` based on recorded equivalence, initialization parity, synthetic determinism, reload, and scientific records, while preserving Run 20 `BLOCKED_DETERMINISM`.

## D-020C — Corrective Reproducibility Closure (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Accept Run 21 as `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` and complete read-only corrective auditing of artifacts, target transforms, AU04/eval identities, baselines, worker/runner records, histories, and historical gate limitations.

## D-020D — Execution Infrastructure Correction (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Before M07D fitting, implement full atomic 16-point acceptance, fail-closed persistent budget accounting, exclusive attempt identities, no-retry enforcement, runner/watchdog mapping, worker-level matrix hash checks, stage isolation, and reusable negative tests.

## D-020E — Bounded Ablation Direction (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Prioritize clean duplication (`CD01`), augmentation diversity, training population size, and optimizer-update exposure (`AU04_UM01`). Do not execute capacity expansion, fusion redesign, branch masking, or zero-aware loss.

## D-020F — Clean-Duplication Control Roster (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize `CD01` (exact 1x clean copy concatenated after original clean block, `MANwidth` preserved) for `ML01__RP05`, `ML05__RP05`, `DL03__RP05`, `HY03_SINGLE_RAW`, and `HY03_DUAL_CONCAT`.

## D-020G — Optimizer-Update-Matched Controls (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize `AU04_UM01` for `HY03_SINGLE_RAW` (50 epochs) and `HY03_DUAL_CONCAT` (50 epochs), and conditionally for `DL03__RP05` (70 epochs) pending prior verification of actual update counts, batch policy, and effective learning-rate schedule.

## D-020H — Matched Development Protocol (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the existing M05 3-fold `Series + Image` inner CV, frozen M05C configs, frozen `RP05` contract, frozen `HY03 v1.1` architecture, existing `AU04` matrices, and 51 canonical evaluation matrices without repeating valid historical inference.

## D-020I — Scientific Objectives and Analysis (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Keep pooled raw OOF clean MAE and mean corrupted MAE across 16 conditions separate without composite weighting; report `CD01`, augmentation diversity, update-exposure contrasts, zero/positive-width reliability, CCC, tolerance, resource usage, and Pareto analysis.

## D-020J — Bounded Compute Authorization (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize at most `8` new variants, `24` primary fits, `408` evals, `1,661,376` new rows, `24` artifacts, `1,800 s` per attempt, and `21,600 s` cumulative scientific time, with no automatic retries, no budget extension, and no M07C-R budget transfer.

## D-020K — Final Candidate Selection Preparation (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize preparation of proposed finalist roster, frozen procedure specs, Protocol B, 5-fold sensitivity, Protocol C LOSO, and Reference Track plans without executing outer evaluation or final refits.

## D-020L — M07D Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Stop after M07D and await explicit researcher review before any HPO, `HY01/02/04/05`, stacking, final refit, Protocol A val/test, Protocol B/C, 5-fold sensitivity, LOSO, or Reference Track.

## D-021A — Formal Closure of M07 Enhancement Development (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Formally close M07 enhancement development after Run 22 (`M07D_20261201_210337_DESKTOP-CQB09OU`, `54` unique variants, `162` fits, `2,754` evals, `11,214,288` rows); freeze all M07 decisions and perform a read-only corrective audit of Run 22 deliverables without rewriting historical M07 files.

## D-021B — Two-Track M08A Scientific Evaluation Framework (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize M08A as a frozen Protocol B (`protocol_b_series_image_3fold.csv`, `19,098` observations) grouped internal robustness benchmark with two equal-status tracks: Track I (`13` clean-trained frozen baselines `B01–B13`) and Track II (`11` enhancement finalists `E01–E11`), deduplicated into `22` unique pipelines (`E01=B01` and `E02=B04`) evaluated across `CLEAN + P01–P16` (`17` conditions, `51` canonical matrices).

## D-021C — Protocol B Split Purity and Zero Leakage (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Use the existing frozen Protocol B 3-fold `Series+Image` grouped CV manifest (`19,098` rows) with zero cross-fold leakage, zero Protocol A contamination, and full `Series`, `Image`, `Gridline`, `Stage`, and zero/positive-width provenance.

## D-021D — Fresh Fold-Local Training Augmentation and Perturbation Integrity (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Generate fresh fold-local training augmentation matrices (`AU01–AU04`) strictly from Protocol B fold training rows using isolated namespace `80023` (`BASE_SEED=42`, `PCG64`, `SeedSequence([42, 80023, fold_id, policy_idx, component_idx])`), while evaluating frozen `P01–P16` exclusively on held-out clean validation rows.

## D-021E — Frozen Procedure Contracts and No Hidden Retuning (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Freeze all hyperparameters, representation specs (`RP00`, `RP02`, `RP05`), augmentation specs (`AU00–AU04`), `HY03 v1.1` architectures/schedules, and neural monitoring rules; prohibit HPO, M07E, `HY01/02/04/05`, stacking, `CD01`/`UM01` experiments, and `DL03` 70-epoch recovery.

## D-021F — Bounded Compute and Representative Resource Feasibility Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize at most `22` unique pipelines, `66` grouped fits, `1,122` evals, `7,142,652` prediction rows, `66` artifacts/contexts, `1,800 s` per non-foundation complete attempt, `7,200 s` per `FM03` complete attempt, and `57,600 s` cumulative scientific time; enforce a mandatory bounded synthetic readiness and representative resource feasibility gate before main execution.

## D-021G — Evidence-Driven Acceptance Gate and Corrected Durable Budget Ledger (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Replace all hard-coded `True` acceptance flags with evidence-driven checks (`16`-point gate) and enforce fail-closed durable SQLite lifecycle states (`RESERVED` -> `TRAINING` -> `TRAINED` -> `EVALUATING` -> `ACCEPTED`/`FAILED`), no silent ledger recreation, terminal state immutability, complete-attempt monotonic deadlines, worker-level hash checks, and integration-level negative testing.

## D-021H — Controlled Scientific Reporting Without Composite Ranking Distortion (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Keep pooled raw OOF clean MAE and mean corrupted MAE across `16` conditions separate without composite weighting; report Track I and Track II leaderboards, enhancement contrasts, three Pareto frontiers, zero/positive-width reliability, subgroup summaries, measurement agreement, and independent NumPy verification.

## D-021I — Deferral of Sensitivity, LOSO, Reference Track, and Final Statistical Inference (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Defer 5-fold sensitivity (`M08B`), Protocol C LOSO, Reference Track execution, cluster-aware inferential hypothesis testing (`M08C`), domain adaptation, final full-dataset refits, and manuscript edits (`M09`) to future authorized milestones; prepare their structured plans only as `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.

## D-021J — Environment Preservation and Controlled Archive Partitioning (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve all `9` Python virtual environments untouched (`0` package changes), verify before/after hashes of environments and protected files, and partition `for_review` prediction evidence into model-group zip archives with `M08A_PREDICTION_ARCHIVE_INDEX.csv` and `SHA256SUMS.txt`.

## D-021K — No-Optimization, No-Leakage, and Honest-Failure Governance (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Enforce zero hyperparameter retuning, zero test/validation leakage into training or augmentation, and honest `BLOCKED_*` / `FAILED` reporting on any resource, persistence, or parity failure without weakening criteria.

## D-021L — M08A Stop Gate (2026-12-01)
- Status: APPROVED BY RESEARCHER
- Decision: Stop after Run 23 (`M08A`), record `EXP-020` in `docs/EXPERIMENT_LOG.md`, deliver `for_review/result_run_23_M08A.md`, and await explicit researcher review before `M08B`, `M08C`, Reference Track, or manuscript finalization.

## D-022A — M08A Numerical Integrity Acceptance (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the numerical integrity of the `6,711,804` existing Run 23 prediction rows, exact original `MANwidth` values, canonical held-out ordering, and nonnegative clipping; this acceptance does not establish full procedure compliance or approved-roster completion.

## D-022B — Protocol Deviation Classification (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Classify researcher-reviewed Run 23 (`M08A_20261201_232116_DESKTOP-CQB09OU`) as `PARTIAL_WITH_PROTOCOL_DEVIATION` in a separate researcher acceptance addendum while preserving the original Run 23 `COMPLETE` report and all historical evidence unchanged.

## D-022C — Approved Roster Reconciliation (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve exact `D-021E` (`E01–E11`) and `D-021F` (`B01–B13`) as authoritative scientific authorization; independently reconcile matching definitions, unresolved `E11`, `5` missing approved pipelines, and `5` unauthorized substitute pipelines without retrospectively authorizing substitutes.

## D-022D — Primary Metric Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recompute all saved prediction evidence using raw MAE, raw RMSE, raw Lin's CCC, and raw clean/corrupted robustness objectives as primary metrics, report nonnegative-clipped metrics separately, restore analytical tolerances `±5/±10/±20/±50 µm` (excluding `30 µm` from primary reporting), and correct zero-width terminology.

## D-022E — Pareto and Scientific Reporting Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recompute exact mathematical Pareto Frontiers A, B, and C using unrounded raw objectives and correct roster subsets, and separate strict procedure-verified, provisional matching-definition, unauthorized exploratory, and partial/rejected tables without repeating fitting or inference.

## D-022F — Actual Procedure Provenance Audit (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Audit actual `HY03 v1.1` architecture (`V06` vs `dual-concat`), raw/SNV preprocessing, frozen configurations, training histories, epoch/update counts, `TabR`/`TabM` monitoring and retrieval memberships, and model-specific procedures strictly from existing historical evidence.

## D-022G — Foundation and Signal Reload Audit (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve all four historical `G08` failures (`SG06` fold 0, `FM03` folds 0–2), audit existing artifacts, contexts, paired reload probes, frozen tolerance provenance, and any rejected predictions without widening tolerances or running new reload probes.

## D-022H — Execution Infrastructure Evidence Closure (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Audit actual Run 23 controller, budget ledger, acceptance gate, workers, integration tests, SQLite database (read-only), complete-attempt deadlines, all `1,056` (`66 × 16`) gate assessments, and resource records without fabricating missing evidence.

## D-022I — Data Identity and Packaging Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Verify existing Protocol B fitting, monitoring, retrieval, and context memberships, `AU04` matrices, `51` evaluation matrices, target hashes, and source dependency closure; add internal checksum manifests to new corrective packages without modifying historical archives.

## D-022J — Missing-Scope Completion Planning (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Prepare a bounded `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` completion proposal (`M08A-C`) for the `5` missing approved pipelines (`15` fits, `255` evals, `1,623,330` rows) and any audit-established conditional scope; no future scientific execution is authorized.

## D-022K — M08A-R Read-Only Scope (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize strictly read-only historical auditing, saved-prediction metric recomputation, corrective documentation, analysis-only notebook, safe non-scientific tests, and evidence packaging.

## D-022L — Mandatory M08A-R Stop Gate (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Execute zero scientific fitting, inference, reload probes, augmentation generation, recovery retries, tolerance amendments, HPO, `M08B`, `LOSO`, Reference Track, inferential tests, or final refits; stop after Run 24 (`M08A-R`) and await explicit researcher review.

## D-023A — M08A-R Corrective Closure Acceptance (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept Run 24 (`M08AR_20261202_105208_DESKTOP-CQB09OU`) as `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`; preserve all `6,711,804` historical predictions, corrected raw/nonnegative metrics, corrected Pareto evidence, and parent Run 23 `PARTIAL_WITH_PROTOCOL_DEVIATION` status without repeating existing scientific procedures.

## D-023B — HY03 Identity and Historical Provenance (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept `E11` as a naming discrepancy based on artifact audit evidence supporting `HY03-V06` gated architecture (`132,481` trainable parameters, `100` epochs) and accept `E06`/`E11` raw/SNV preprocessing evidence with historical-source limitations; do not refit `HY03`, and distinguish expected optimizer-update counts from measured counts.

## D-023C — Governance and Exact Authorization Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Create an append-only erratum for rewritten `D-021` decision mappings, preserve the exact researcher authorization snapshot, use an immutable pipeline-fingerprint allowlist, and block any planned execution roster containing missing, extra, or substituted scientific definitions.

## D-023D — Acceptance and Persistent Budget Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Correct `G01–G16` evidence integration by eliminating precommit `atomic_commit_ok=True` assumptions, binding worker/attempt/config/target/membership fingerprints, recomputing reload differences independently, verifying exact prediction keys and units, and enforcing durable SQLite reservations, exclusive attempt directories, lifecycle events, and complete-attempt accounting.

## D-023E — Worker Isolation and Resource Correction (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Use predefined synthetic reload probes, label-free inference inputs, separate target scoring, exact existing evaluation profile fingerprints, exact source-row ordering, `peak_vram_delta_mib` mapping, and fail-closed missing-field handling while preserving rejected evidence.

## D-023F — Mandatory Corrective Preflight and Readiness (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize execution infrastructure corrections, safe integration-level negative tests, source dependency closure, bounded synthetic readiness, and representative synthetic resource profiling; freeze model-specific reload contracts before scientific launches without amending historical reload tolerances or recovering old models.

## D-023G — Exact Missing-Scope Completion Roster (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize only `E03` (`ML01__RP05__AU03`), `E04` (`ML01__RP05__AU01`), `E05` (`ML01__RP05__AU02`), `E09` (`DL03__RP05__AU03`), and `E10` (`ML01__RP02__AU04`) on the existing three Protocol B folds using frozen `M05C` configurations and `RealMLP` fixed `140` epochs.

## D-023H — Fresh Augmentation and Canonical Evaluation Reuse (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize `9` new fold-local `AU01–AU03` training augmentation realizations (`namespace=80023`, `PCG64`, frozen component RNG, exact training-only memberships, target duplication), reuse verified existing `AU04` matrices, and reuse existing `51` canonical evaluation profile matrices without regenerating corruptions.

## D-023I — Bounded Compute Authorization (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize at most `5` pipelines, `15` primary grouped fits, `255` evaluations, `1,623,330` new prediction rows, `15` primary fitted artifacts, `1,800 s` per complete attempt, and `10,800 s` cumulative scientific execution, subject to mandatory feasibility gate with no automatic retries, extensions, or historical budget transfer.

## D-023J — Integrated Scientific Reporting (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Combine eligible new evidence with preserved historical approved-definition evidence without repeated inference; report raw primary objectives, separate nonnegative metrics, zero/positive-width reliability, analytical tolerances `±5/±10/±20/±50 µm`, subgroups, CCC, resource usage, prediction consistency, and exact Pareto A/B/C while keeping unauthorized evidence separate.

## D-023K — Conditional Baseline Recovery Deferral (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve historical failures (`SG06` fold 0, `FM03` folds 0–2); execute zero recovery, diagnostics, tolerance amendments, AMP modifications, or inference for `SG06`/`FM03`, and prepare a separate bounded recovery proposal only.

## D-023L — Mandatory M08A-C Stop Gate (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Prohibit HPO, architecture development, `HY01/02/04/05`, stacking, new augmentation families, clean-duplication ablations, historical retraining, 5-fold sensitivity, LOSO, Reference Track, new inferential testing, and final refit; complete analysis, notebook, internal checksum manifests, and packages, then stop for researcher review.

## D-024A — M08A-C Numerical Scientific Acceptance (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the `5` completed approved pipelines, `15` recorded accepted grouped fits, `255` condition evaluations, and all `1,623,330` independently verified new prediction rows from Run 25 (`M08AC_20261202_114234_DESKTOP-CQB09OU`) without repeating `M08A-C`.

## D-024B — Integrated Protocol B Checkpoint Acceptance (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept Run 25 as `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`20/22` complete approved unique definitions, Track I `11/13`, Track II `11/11`, `6,493,320` complete approved prediction rows) while preserving all historical deviations and provenance caveats.

## D-024C — Integrated Scientific Findings Preservation (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Accept the corrected raw metric evidence, observed `6`-member integrated Pareto frontier, `E05` mean-robustness result, `E10` worst-condition result, and `E09` zero-width findings as descriptive internal evaluation evidence without claiming statistical superiority.

## D-024D — Corrective Infrastructure Closure (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Fix immutable precommit/postcommit gate-report separation, actual `G16` hash linkage, restart publication, ordered membership evidence, actual effective procedure records, `G08`-before-scientific-inference ordering, and complete-attempt deadline accounting without modifying historical ledgers or reports.

## D-024E — Actual Source and Analysis Closure (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Complete recursive source dependency coverage, actual augmentation preparation source, exact researcher authorization snapshots, independent saved-prediction verification, and substantive reproducible analysis notebook without repeating historical fitting or inference.

## D-024F — Bounded SG06 Synthetic Numerical Diagnostics (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize synthetic-only `MultiROCKET-HYDRA` (`SG06`) diagnostics on same-artifact repeatability, persistence/reload, dtype, memory layout, and threading while preserving the original scientific configuration and historical failed fold 0.

## D-024G — Bounded FM03 Synthetic Numerical Diagnostics (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize synthetic-only `TabICLv2` (`FM03`) diagnostics using historical `use_amp="auto"` and diagnostic `use_amp=False`, checkpoint/context identity, preprocessing, offload, ensemble behavior, persistence/reconstruction, and repeatability without actual held-out profiles or labels.

## D-024H — Existing Artifact and Context Inventory (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Conduct read-only audit of existing `SG06` fold 0 artifact and `FM03` folds 0–2 contexts, paired probes, actual source, and persistence metadata to identify artifact-based recovery feasibility without actual-data inference or refitting.

## D-024I — Prospective Numerical Acceptance Planning (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Prepare model-specific prospective reload/repeatability contracts grounded in synthetic diagnostic evidence, precision considerations, and resource feasibility without freezing or applying any new scientific tolerance without subsequent researcher approval.

## D-024J — Bounded Technical Diagnostic Authorization (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Limit Run 26 to one technical diagnostic cycle, maximum `12` explicitly registered synthetic jobs, `600 s` per job, and `3,600 s` cumulative diagnostic execution, with zero automatic retries, environment modifications, checkpoint downloads, or budget extensions.

## D-024K — Scientific Recovery and Sensitivity Planning (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Prepare exact bounded proposals for potential `SG06` fold 0 and `FM03` folds 0–2 recovery (`430,848` max missing accepted predictions) plus preliminary 5-fold sensitivity, `LOSO`, and Reference Track plans without scientific execution.

## D-024L — M08A-F Mandatory Stop Gate (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Execute zero actual-data fitting, held-out inference, historical reload-probe inference, tolerance amendments, scientific AMP/backend changes, HPO, augmentation generation, architecture development, 5-fold, `LOSO`, Reference Track, inferential testing, or final refits; stop after Run 26 technical diagnostics for researcher review.

## D-025A — Researcher Acceptance of Run 26 (`M08A-F`) Technical Diagnostics (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Formally accept Run 26 (`M08AF_20261202_141256_DESKTOP-CQB09OU`) with status `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`11/12` synthetic jobs `COMPLETED`, `1/12` `FM-D06` `FAILED` under disallowed `use_amp=False`, `796.88 s` total runtime, `4` SHA-256 verified ZIPs). Document the numerical interpretation erratum that `SG06` fold 0 historical probe discrepancy (`3.0517578125e-05 µm`) equals `4` local Float32 ULPs at `~72.88937 µm` (`1` ULP = `7.62939453125e-6 µm`).

## D-025B — Strict Bounded Scientific Recovery Scope (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize Run 27 (`M08A-FR`) to recover strictly `4` slots across Protocol B (`CLEAN + P01–P16`, reusing existing `51` canonical evaluation matrices): `SG06-F0-SA` (`SG06__RP00__AU00` fold `0`) and `FM03-F0-FB`, `FM03-F1-FB`, `FM03-F2-FB` (`FM03__RP00__AU00` folds `0, 1, 2`). All other `20/22` approved complete pipelines and Run 23–25 evidence remain untouched.

## D-025C — `SG06` Artifact-Reload Recovery Contract (`SG06-F0-SA`) (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recover `SG06` fold `0` strictly by reloading existing serialized artifact `SG06__RP00__AU00__fold_0.pkl` (`0` refits). Prospective absolute reload/repeatability tolerance is frozen at `<= 1e-4 µm` (`0.0001 µm`) on the predefined 64-row synthetic probe (`Load A` vs `Load B`), accompanied by `1` exact historical-probe replay against saved original Run 23 predictions.

## D-025D — `FM03` Context-Reconstruction Recovery Contract (`FM03-F0-FB`..`F2-FB`) (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recover `FM03` (`TabICLv2`) folds `0, 1, 2` using exact context reconstruction (`Option F-B`, max `2` context constructions per fold = `6` total) with `use_amp="auto"`, `offload_mode="cpu"`, `batch_size=1`, `n_estimators=16`, `use_fa3=False`, `random_state=42`, local checkpoint `tabicl-regressor-v2-20260212.ckpt`, CUDA enabled, and prospective context-reconstruction tolerance `<= 0.10 µm` on the predefined 64-row synthetic probe (`Context A` vs `Context B`). `Context B` must remain alive through controller `G08` readiness verification and `17`-condition held-out inference.

## D-025E — Mandatory Corrective Controller & Feasibility Gate Prior to Scientific Execution (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Implement and verify the full `M08A-FR` recovery ledger, `G01–G16` gates, workers, and controller with fixture-based integration tests (`M08AFR_CORRECTIVE_START_GATE.json`) before executing any scientific recovery slot. No automatic retries, tolerance widening, or AMP-disabled recovery is permitted.

## D-025F — Strict Recovery Compute & Row-Count Caps (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Enforce hard caps: `4` slots max, `0` `SG06` refits, `6` `FM03` context constructions, `1` `SG06` historical-probe replay, `68` fold-condition evaluations, `430,848` new predictions (`SG06` F0 `106,182`; `FM03` F0 `106,182`, F1 `109,548`, F2 `108,936`), `1,800 s` `SG06` wall-clock cap, `7,200 s`/fold `FM03` wall-clock cap, and `23,400 s` cumulative execution cap.

## D-025G — Immutability, Label-Free Inference & Environment Preservation (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve all Run 23–26 files, ledgers, and ZIP archives immutably; keep held-out worker inputs strictly label-free (`51` eval matrices); preserve all `9` virtual environments (`env_unchanged=True`); perform zero checkpoint downloads (`allow_auto_download=False`).

## D-025H — Integrated Protocol B Closure Policy (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Integrate **only newly `ACCEPTED`** Run 27 recovery slots with preserved Run 23–25 Protocol B evidence (`20/22` approved complete, `6,493,320` rows; up to `22/22`, `7,142,652` rows), recomputing Track I and Track II raw/nonnegative metrics, Pareto Frontiers A/B/C, zero/positive-width, tolerances, and subgroups with independent NumPy verification.

## D-025I — Visualization & Notebook 14 Execution (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Generate integrated Protocol B publication figures (`PNG` + `SVG`) and execute `notebooks/14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb` with `.html` export.

## D-025J — Prospective Sensitivity & Reference Track Planning Only (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Verify existing `protocol_b_series_image_5fold.csv` and `protocol_c_leave_one_series_out.csv` manifests and prepare `M08B1`, `M08B2`, Reference Track, and `M08C` proposals strictly marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.

## D-025K — Verified Archive Packaging & Experiment Logging (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Package verified Run 27 ZIP archives with `INTERNAL_SHA256_MANIFEST.csv` and `M08AFR_SHA256SUMS.txt`, append `EXP-024` to `docs/EXPERIMENT_LOG.md`, and produce `for_review/result_run_27_M08A_FR.md` in Indonesian.

## D-025L — M08A-FR Mandatory Stop Gate (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Stop cleanly after Run 27 integrated Protocol B closure, packaging, and handoff without executing `M08B1`, `M08B2`, Reference Track, `M08C`, or any unauthorized refits/HPO/domain adaptation.

## D-025 Mapping Erratum Reference (2026-12-03)
- Status: APPEND-ONLY GOVERNANCE ERRATUM
- Note: Historical `D-025A`–`D-025L` entries above were recorded as agent summaries during Run 27 and are preserved verbatim. See `M08B1_D025_AUTHORIZATION_MAPPING_ERRATUM.md` and `M08B1_D025_EXACT_AUTHORIZATION_SNAPSHOT.md` for the researcher-vs-recorded mapping and discrepancies. Generated historical renumbering does not supersede explicit researcher authorization.

## D-026A — M08A-FR numerical scientific acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima seluruh 430.848 independently verified new prediction rows, empat recorded accepted recovery slots, 68 condition evaluations, cross-load/context numerical evidence dan SG06 historical replay. Tidak mengulang Run 27.

## D-026B — Integrated Protocol B closure
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 27 sebagai COMPLETE_WITH_DOCUMENTED_LIMITATIONS dengan 22/22 complete approved definitions, Track I 13/13, Track II 11/11 dan 7.142.652 approved prediction rows. Pertahankan historical deviations, original G08 failures dan provenance distinctions. Tutup seluruh M08A recovery cycle.

## D-026C — Scientific findings preservation
- Status: APPROVED BY RESEARCHER
- Decision: Terima independently recomputed primary raw MAE objectives seluruh 22 pipelines, six-member integrated Pareto frontier, competitive FM03 clean accuracy, SG06 baseline worst-condition result dan existing enhancement findings sebagai descriptive internal evaluation evidence. Tidak menyatakan statistical superiority.

## D-026D — Governance and numerical evidence erratum
- Status: APPROVED BY RESEARCHER
- Decision: Buat append-only D-025 mapping erratum dengan exact researcher authorization snapshot. Koreksi FM-D06 failure sebagai watchdog resource violation pada authorized synthetic AMP-disabled diagnostic. Dokumentasikan missing same-object repeatability vectors, handshake linkage dan complete-attempt timing limitations tanpa merekayasa historical evidence.

## D-026E — Mandatory executable source and controller preflight
- Status: APPROVED BY RESEARCHER
- Decision: Kumpulkan actual Run 27 controller, workers, tests, numerical verification, scoring dan analysis dependencies secara read-only. Integrasikan evidence-driven acceptance, persistent fail-closed budget, immutable hashes, strict identity, G08-before-inference dan complete-attempt accounting pada actual Run 28 controller. Wajib actual fixture integration tests tanpa historical fitting/inference ulang.

## D-026F — Exact five-fold finalist roster
- Status: APPROVED BY RESEARCHER
- Decision: Setujui 12 unique pipelines: E01/B01 Extra Trees Raw, B02 Random Forest Raw, E03 Extra Trees RP05 AU03, E04 Extra Trees RP05 AU01, E06 HY03 Single AU04 50 epochs, E05 Extra Trees RP05 AU02, E07 Extra Trees RP05 AU04, E08 LightGBM RP05 AU04, E10 Extra Trees RP02 AU04, E09 RealMLP RP05 AU03, B09 TabICLv2 Raw dan B11 MultiROCKET-HYDRA Raw. Pertahankan seluruh 32 permanent model IDs.

## D-026G — Five-fold grouped sensitivity protocol
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan existing frozen Series+Image five-fold manifest pada 19.098 observations. Gunakan exact frozen historical configurations, representation dan training procedures, termasuk RealMLP fixed 140 epochs dan HY03 Single fixed 50 epochs. Tidak ada HPO, held-out early stopping atau model redesign. Klasifikasikan sebagai grouped internal sensitivity evaluation.

## D-026H — Fold-local augmentation and evaluation identity
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan fresh five-fold training-only AU01–AU04 realizations dengan satu augmented copy per original fitting row, unchanged MANwidth, frozen augmentation semantics, PCG64 dan proposed new namespace 80028. Repartition existing canonical corruption profiles berdasarkan exact source-row identities agar numerical corruption realization tetap sama dengan Protocol B three-fold. Wajib identity gate, tanpa silent regeneration.

## D-026I — Prospective model-specific numerical contracts
- Status: APPROVED BY RESEARCHER
- Decision: Setujui SG06 maximum absolute fitted-artifact reload tolerance 1e-4 µm dan FM03 context-reconstruction tolerance 0,10 µm khusus Run 28, dengan exact predefined synthetic probes, independent verification dan G08-before-inference. Pertahankan SG06 CPU frozen configuration serta FM03 AMP auto, CPU offload, exact checkpoint dan CUDA. Maksimum dua FM03 contexts per fold, designated verified context untuk inference. Model lain mempertahankan existing approved numerical contracts.

## D-026J — Bounded M08B1 compute authorization
- Status: APPROVED BY RESEARCHER
- Decision: Maksimum 12 pipelines, 55 conventional/neural/signal primary fits, lima primary FM03 context procedures plus maksimum lima verification contexts, 60 primary grouped procedures, 1.020 scientific fold-condition evaluations dan 3.895.992 scientific prediction rows. Proposed ceiling 1.800 detik per non-foundation attempt, 7.200 detik per FM03 attempt dan 57.600 detik kumulatif. Wajib feasibility gate, no automatic retry, no budget extension dan no historical budget transfer.

## D-026K — Sensitivity scientific reporting
- Status: APPROVED BY RESEARCHER
- Decision: Laporkan pooled raw clean MAE, mean corrupted MAE, worst-condition, raw RMSE, CCC, separate nonnegative metrics, analytical tolerances ±5/10/20/50 µm, zero/positive-width, Series/Stage/image subgroups, resources, Pareto dan matched three-fold versus five-fold descriptive sensitivity analysis. Lengkapi actual saved-prediction recomputation, source dependencies dan substantive notebook. Siapkan exact proposed LOSO roster.

## D-026L — M08B1 mandatory stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Tidak ada HPO, additional recovery cycle, new architecture, HY01/HY02/HY04/HY05, stacking, new augmentation family, domain adaptation, Protocol A re-evaluation, LOSO execution, Reference Track execution, new inferential testing atau final refit. Berhenti setelah M08B1 untuk researcher review.

## D-027A — M08B1 numerical scientific acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima seluruh 3.506.148 independently verified existing prediction rows, 54 recorded accepted slots dan 918 condition evaluations, terdiri dari 10 complete pipelines dan empat accepted FM03 folds. Pertahankan complete versus partial coverage. Tidak mengulang accepted procedures.

## D-027B — Run 28 partial closure classification
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan Run 28 sebagai PARTIAL_SCIENTIFIC_COVERAGE dan klasifikasikan corrective infrastructure sebagai PARTIAL_WITH_DOCUMENTED_LIMITATIONS melalui separate researcher addendum. Pertahankan original reports, failed slots dan historical evidence.

## D-027C — Scientific sensitivity findings preservation
- Status: APPROVED BY RESEARCHER
- Decision: Terima independently recomputed five-fold raw MAE objectives, five-member matched Pareto frontier, observed Extra Trees clean/robustness leaders, RealMLP zero-width findings dan SG06 robustness sensitivity sebagai descriptive internal evidence. Tidak menyatakan statistical superiority.

## D-027D — Governance and budget reconciliation
- Status: APPROVED BY RESEARCHER
- Decision: Terima exact D-026 mapping dan append-only D-025 erratum. Koreksi 20.053,23 detik sebagai recorded accepted-attempt time. Rekonsiliasi actual failed-attempt durations, fitting-completion classification dan resource evidence secara read-only tanpa mengubah historical SQLite atau merekayasa missing logs.

## D-027E — Executable corrective infrastructure
- Status: APPROVED BY RESEARCHER
- Decision: Perbaiki hard-coded G01–G06, actual G16 postcommit linkage, failed-attempt accounting, strict worker identity, evidence-bound G08 dan systemic failure containment. Wajib actual integration-level negative tests termasuk HY03 loader signature dan end-to-end G08 rejection. Tidak mengulang historical fitting atau accepted inference.

## D-027F — HY03 existing artifact inventory
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan read-only audit atas lima existing Run 28 HY03 fitted artifacts, actual binary hashes, architecture 63.169 parameters, pooling buffer, target statistics, frozen configuration, 50-epoch training evidence, fitting memberships dan AU04 identities. Block unresolved artifacts dan pertahankan original loader failures.

## D-027G — Prospective HY03 artifact numerical contract
- Status: APPROVED BY RESEARCHER
- Decision: Setujui same-artifact independent Load A versus Load B numerical verification dengan maximum absolute tolerance 1e-5 µm pada predefined synthetic probe. Pertahankan qualified provenance karena original fitted-object prediction vector belum tersedia. Gunakan designated verified Load B untuk scientific inference.

## D-027H — Bounded HY03 artifact recovery
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan hanya E06 HY03 Single Raw AU04_UM01 folds 0–4 dengan exact existing fitted artifacts dan corrected loader invocation, frozen HY03 v1.1 configuration, CUDA FP32 serta existing five-fold evaluation matrices. Zero scientific refit, no automatic retries, no replacement artifacts.

## D-027I — FM03 numerical rejection preservation
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan FM03 fold 0 FAILED_G08 dengan actual maximum discrepancy 0,124099731 µm. Terima empat existing accepted folds sebagai partial evidence. Tidak menjalankan FM03 recovery, tolerance widening, AMP/backend modification atau additional context constructions pada Run 29.

## D-027J — Bounded M08B1-R compute authorization
- Status: APPROVED BY RESEARCHER
- Decision: Maksimum lima artifact recovery slots, sepuluh artifact loads, zero scientific fits, 85 condition evaluations dan 324.666 new scientific prediction rows. Proposed ceiling 600 detik per complete attempt dan 3.000 detik kumulatif. Wajib feasibility gate tanpa automatic retries, budget extension atau historical budget transfer.

## D-027K — Integrated sensitivity closure and future planning
- Status: APPROVED BY RESEARCHER
- Decision: Integrasikan hanya newly accepted HY03 evidence dengan preserved Run 28 predictions. Recompute raw/nonnegative metrics, matched three-fold versus five-fold analysis, zero/positive-width, tolerances, subgroups, Pareto A5/B5/C5 dan exact coverage. Lengkapi substantive analysis notebook dan actual source packages. Siapkan final proposed LOSO roster serta Reference Track dan statistical plans.

## D-027L — M08B1-R mandatory stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Tidak ada HY03 refitting, FM03 recovery, new augmentation, corruption regeneration, HPO, architecture development, additional recovery cycle, LOSO execution, Reference Track execution, new inferential testing atau final refit. Jika artifact recovery gagal, preserve incomplete evidence dan berhenti untuk researcher review.

## D-028A | Run 29 technical failure acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 29 sebagai FAILED dengan lima recorded BLOCKED_FITTED_STATE slots, zero new scientific predictions dan zero scientific refitting. Pertahankan original Run 28 loader failures dan Run 29 KeyError evidence. Tidak mengulang Run 29.

## D-028B | Formal five-fold sensitivity closure
- Status: APPROVED BY RESEARCHER
- Decision: Tutup M08B1/M08B1-R sebagai PARTIAL_SCIENTIFIC_COVERAGE dengan 10/12 complete pipelines, 54/60 accepted slots, 918 evaluations dan 3.506.148 accepted predictions. Pertahankan HY03 incomplete dan FM03 four-fold partial evidence. Tidak menjalankan additional five-fold recovery.

## D-028C | Historical artifact and operation reconciliation
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan lima existing HY03 artifacts beserta current hashes dan qualified historical provenance. Koreksi reserved versus actual model-load/probe operation terminology berdasarkan inspected execution path. Expected 59.800 optimizer steps bukan measured counts. Jangan mengubah historical SQLite atau fitted binaries.

## D-028D | Historical budget and reporting acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 28 reconstructed failed-attempt time 1.303,402455 detik dan combined reconciled time 21.356,633455 detik sebagai timestamp-derived evidence dengan limitations. Terima Run 29 recorded failed-attempt time 17,595 detik. Klasifikasikan copied historical scientific tables sebagai preserved evidence, bukan new independent recomputation.

## D-028E | Mandatory actual-dependency corrective preflight
- Status: APPROVED BY RESEARCHER
- Decision: Perbaiki actual TargetStandardizer schema contract, worker-level operation accounting, systemic failure containment, hard-coded acceptance callers, strict identity, complete-attempt accounting, watchdog resource mapping dan actual G16 linkage. Lengkapi recursive source dependencies. Wajib integration tests yang menjalankan actual failing verifier interfaces, bukan hanya mocked PASS evidence.

## D-028F | Bounded synthetic executable readiness
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan maksimum delapan explicitly registered synthetic-only readiness jobs, 600 detik per job dan 3.600 detik cumulative, untuk actual HY03 persistence/standardizer/worker path serta model-specific LOSO capacity readiness yang diperlukan. Tidak menggunakan actual held-out data, historical fitted-artifact recovery, environment changes, checkpoint download atau automatic retry.

## D-028G | Exact LOSO scientific roster
- Status: APPROVED BY RESEARCHER
- Decision: Setujui hanya delapan unique pipelines E01/B01 Extra Trees Raw, E05 Extra Trees RP05 AU02, E07 Extra Trees RP05 AU04, E10 Extra Trees RP02 AU04, E09 RealMLP RP05 AU03, E06 HY03 Single Raw AU04_UM01 fixed 50 epochs, B09 TabICLv2 Raw dan B11 MultiROCKET-HYDRA Raw. Pertahankan seluruh 32 permanent model IDs dan frozen configurations.

## D-028H | Protocol C and canonical input identity
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan existing frozen four-Series LOSO manifest pada 19.098 observations dengan complete held-out Series exclusion. Izinkan fresh training-only AU02, AU03 dan AU04 per LOSO fold, satu augmented copy per original fitting row, unchanged MANwidth, frozen PCG64 semantics dan proposed namespace 80030. Repartition existing canonical corruption realizations menjadi 68 LOSO fold-condition matrices tanpa corruption regeneration.

## D-028I | Prospective LOSO numerical and procedure contracts
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan frozen CUDA FP32 HY03 v1.1 50 epochs, RealMLP fixed 140 epochs, SG06 CPU configuration dan FM03 AMP auto/CPU offload/exact checkpoint. Gunakan HY03 dan model lain existing approved persistence contracts, SG06 maximum reload discrepancy 1e-4 µm dan FM03 context-reconstruction criterion 0,10 µm, khusus prospective LOSO. Maksimum dua FM03 contexts per fold. Wajib G08-before-inference, no tolerance widening dan no scientific backend changes.

## D-028J | Bounded M08B2 scientific compute authorization
- Status: APPROVED BY RESEARCHER
- Decision: Maksimum delapan pipelines, 28 conventional/neural/signal fits, empat primary FM03 context procedures dan maksimum empat verification contexts, 32 primary grouped procedures, 544 condition evaluations dan 2.597.328 scientific predictions. Proposed ceilings 1.800 detik per non-foundation attempt, 7.200 detik per FM03 attempt dan 43.200 detik cumulative. Wajib actual resource feasibility, no automatic retry, no budget extension dan no historical budget transfer.

## D-028K | LOSO scientific analysis and reproducibility
- Status: APPROVED BY RESEARCHER
- Decision: Laporkan observation-pooled dan Series-balanced raw clean/mean-corrupted/worst MAE, raw RMSE, CCC, separate nonnegative metrics, analytical tolerances ±5/10/20/50 µm, zero/positive-width, per-Series generalization, subgroup, resources, prediction consistency, Pareto dan matched descriptive comparison dengan Protocol B. Lengkapi actual saved-prediction recomputation, substantive notebook, source manifests dan evidence packaging.

## D-028L | M08B2 mandatory stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Tidak ada additional five-fold recovery, historical retraining, HPO, architecture development, new augmentation families, corruption regeneration, domain adaptation, stacking, Reference Track execution, new inferential testing atau final refit. Siapkan exact Reference Track dan statistical plans, kemudian berhenti untuk researcher review.

## D-029A | M08B2 numerical scientific acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima seluruh 2.597.328 independently inspected prediction rows, 32 recorded finalized scientific slots, 544 condition evaluations, delapan complete pipelines dan 4.608 inspected synthetic probe prediction values. Tidak mengulang Run 30.

## D-029B | Formal LOSO closure classification
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 30 sebagai COMPLETE_WITH_DOCUMENTED_LIMITATIONS dengan complete 8/8 numerical scientific coverage. Pertahankan original agent-reported status, seluruh historical deviations dan provenance limitations. Tutup M08B2 tanpa additional recovery.

## D-029C | Scientific findings preservation
- Status: APPROVED BY RESEARCHER
- Decision: Terima independently recomputed observation-pooled dan Series-balanced primary MAE objectives, three-member LOSO Pareto frontier E01/E09/E06, HY03 mean robustness dan worst-Series clean findings, Extra Trees clean/worst-condition findings serta RealMLP zero-width findings sebagai descriptive internal evaluation evidence. Tidak menyatakan statistical superiority.

## D-029D | Synthetic readiness and governance erratum
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan delapan recorded synthetic jobs, lima PASS dan tiga failures, recorded cumulative 1.504,890 detik, actual TargetStandardizer mu_train/std_train/scale_train schema, corrective SR07/SR08 rerun provenance dan SG06 prospective feasibility deviation. Tidak mengulang synthetic readiness Run 30.

## D-029E | Execution and reproducibility reconciliation
- Status: APPROVED BY RESEARCHER
- Decision: Terima recorded scientific time 15.168,004 detik dengan timing limitations. Koreksi HY03 44.850 expected optimizer steps, before/after VRAM terminology, permanent HY03 identity, hard-coded acceptance callers, incomplete watchdog evidence, G08 linkage, source dependency dan internal checksum-manifest limitations. Lakukan read-only reconciliation tanpa mengubah historical files.

## D-029F | Formal AI model-development closure
- Status: APPROVED BY RESEARCHER
- Decision: Tutup seluruh M00–M08B2 AI benchmark, representation development, augmentation development, HY03 architecture development, primary evaluation dan sensitivity cycles. Pertahankan seluruh 32 permanent model IDs. Tidak ada HPO, additional recovery atau new scientific AI fitting sebelum authorized Reference Track procedure.

## D-029G | Original reference provenance audit
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan read-only audit RF03 original AED, RF04 original pretrained DLM dan RF05 architecture-based retrained DLM, termasuk original VBA/MATLAB source, krknet.mat structure, checkpoint provenance, historical implementation, preprocessing, units, pixel conversion dan exact algorithm contracts.

## D-029H | Stored reference descriptive analysis
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan descriptive analysis-only atas existing AEDwidth dan DLMwidth terhadap MANwidth pada exact original 19.098 observations, termasuk pooled/per-Series metrics, zero/positive-width, analytical tolerances, CCC dan matched clean reference comparison. Klasifikasikan stored values sebagai historical references dengan training/evaluation provenance limitations, bukan new leakage-free grouped predictions.

## D-029I | Bounded reference implementation readiness
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan versioned reference adapters dan maksimum enam explicitly registered synthetic-only readiness jobs, 600 detik per job dan 1.800 detik cumulative, untuk original AED faithful port verification, original DLM artifact compatibility dan RF05 frozen architecture/persistence readiness. Tidak menggunakan actual-data scientific fitting/inference, tidak melakukan environment modification atau automatic retry.

## D-029J | Reference numerical and scientific protocol planning
- Status: APPROVED BY RESEARCHER
- Decision: Siapkan exact prospective original AED/DLM numerical reproduction criteria, stored-value reconciliation, unit identity, implementation validation dan conditional RF05 grouped evaluation roster. Jangan menetapkan new scientific tolerance tanpa researcher approval. Bedakan fixed pretrained algorithms dari fold-specific retraining.

## D-029K | Consolidated evidence and final statistical planning
- Status: APPROVED BY RESEARCHER
- Decision: Lengkapi actual Run 30 source/identity evidence secara read-only, substantive consolidated analysis planning, existing Reference Track evidence inventory dan prespecified primary statistical contrasts dengan image-cluster dependence, four-Series limitations dan multiplicity control. Tidak menjalankan inferential analysis.

## D-029L | M08R-A mandatory stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Batasi Run 31 pada reference provenance audit, stored-reference descriptive analysis, versioned implementation preparation dan bounded synthetic readiness. Tidak ada actual-data reference inference, RF05 scientific training, historical recovery, HPO, new architecture, new augmentation, corruption regeneration, inferential testing, final refit atau manuscript finalization. Berhenti untuk researcher review dan exact M08R-B authorization.

## D-030A | Run 31 stored-reference numerical acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima seluruh 19.098 original observations, 38.196 inherited stored reference values, independently verified MANwidth/AEDwidth/DLMwidth identity, corrected primary descriptive metrics dan lima archives dengan 154 verified internal checksum entries. Tidak mengulang Run 31.

## D-030B | M08R-A formal closure and provenance qualification
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 31 sebagai COMPLETE_WITH_DOCUMENTED_LIMITATIONS. Pertahankan original readiness dispositions, native VBA/MATLAB blockers, exact original DLM training membership uncertainty, unresolved stored-output artifact linkage dan seluruh historical evidence. Koreksi Stage dataset menjadi 1–6 serta bedakan method-native clipping dari unclipped neural output.

## D-030C | Exact matched-reference analysis correction
- Status: APPROVED BY RESEARCHER
- Decision: Koreksi primary matched comparison menjadi 22 approved unique AI definitions dengan mengeluarkan empat unauthorized historical substitutions dan mengembalikan RF01, RF02 serta E11. Gunakan exact accepted prediction manifests, canonical definition fingerprints, duplicate rejection, target identity verification, HY03 permanent ID, strict/provisional provenance dan separate five-fold FM03 common-support table. Tidak mengulang scientific fitting/inference.

## D-030D | AED temporal-stack and semantic correction
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan satu versioned RF03 AED Port V2 source-conformance correction atas actual original VBA, termasuk right-side initialization, loop ordering, j±2 boundary conditions, Variant/Null/Empty semantics, local-extrema handling dan exact six-stage Series+Image+Gridline identity. Pertahankan V1 dan dokumentasikan unsupported worksheet-boundary cases tanpa silent algorithm substitution.

## D-030E | Executable corrective preflight and synthetic readiness
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan mandatory actual controller corrections, strict job/worker identity, immutable source and input fingerprints, fail-closed ledger, actual watchdog, complete-attempt deadlines, operation accounting dan integration-level negative tests. Maksimum empat registered synthetic-only readiness jobs, 300 detik per job dan 1.200 detik cumulative. Tidak ada automatic retry atau environment modification.

## D-030F | Prospective AED reproduction criterion
- Status: APPROVED BY RESEARCHER
- Decision: Setujui exact integer pixel-width agreement dan maximum absolute serialization discrepancy 0,0001 µm pada seluruh 19.098 CLEAN observations sebagai prospective stored-AEDwidth reproduction criterion. Freeze V2 sebelum actual-data inference. Tidak melakukan tuning atau tolerance widening setelah observing discrepancies. Native VBA parity tetap unverified.

## D-030G | Bounded conditional RF03 scientific evaluation
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan satu fixed-method AED CLEAN reproduction pass menggunakan exact six-stage ordered stacks. Jika seluruh approved reproduction gates lulus, izinkan P01–P16 menggunakan existing canonical corruption realizations dan complete stack grouping per condition. Maksimum 17 condition evaluations dan 324.666 new predictions, zero fitting. Jika gate gagal, preserve CLEAN diagnostic evidence tanpa corrupted continuation atau retry.

## D-030H | RF04 stored-reference-only closure
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan RF04 sebagai qualified historical stored DLMwidth reference. Tidak menginstal MATLAB/Deep Learning Toolbox, melakukan native inference, reverse-engineering pretrained weights, checkpoint conversion atau environment modification. Corrupted original DLM evidence tetap unavailable.

## D-030I | RF05 controlled fixed-epoch scientific procedure
- Status: APPROVED BY RESEARCHER
- Decision: Setujui RF05 architecture-based 70.113-parameter 1D-CNN, RP00/AU00, fixed 50 epochs, batch size 128, training-only scalar zero-centering, target y_um/3,96875, CUDA FP32 dan frozen historical SGDM configuration termasuk momentum 0,9 serta learning rate 0,001 hingga 0,00001. Verifikasi actual schedule, initialization dan batch contract sebelum execution. No early stopping, HPO atau scientific CPU fallback. Klasifikasikan sebagai prospective controlled retraining, bukan exact MATLAB reproduction atau exact historical M05C procedure.

## D-030J | RF05 grouped evaluation and bounded scientific budget
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan hanya tiga existing primary Protocol B Series+Image grouped folds untuk RF05, maksimum tiga fits, 51 fold-condition evaluations dan 324.666 predictions. Require original/reloaded synthetic-probe maximum discrepancy ≤ 1e-4 µm dan G08-before-inference. Combined RF03/RF05 maximum 649.332 predictions, RF03 600 detik, RF05 1.800 detik per attempt dan 6.000 detik cumulative scientific ceiling. Reuse canonical matrices, no retries atau budget extension.

## D-030K | Integrated Reference Track reporting and statistical planning
- Status: APPROVED BY RESEARCHER
- Decision: Laporkan raw primary dan separate nonnegative metrics, exact evidence categories, reproduction versus measurement discrepancy, matched CLEAN comparison, eligible corruption robustness, zero/positive-width, tolerances, subgroup, CCC, resources dan independent saved-prediction recomputation. Lengkapi actual source dependencies, substantive notebook, internal manifests serta final proposed prespecified cluster-aware statistical contrast family.

## D-030L | M08R-B mandatory final scientific stop
- Status: APPROVED BY RESEARCHER
- Decision: Tutup Reference Track setelah satu bounded Run 32 cycle, termasuk jika RF03/RF05 blocked atau partial. Tidak ada additional recovery, RF04 execution, five-fold/LOSO RF05, new AI experiments, HPO, architecture development, augmentation generation, corruption regeneration, inferential testing, final refit atau manuscript finalization. Berhenti untuk researcher review dan exact M08C authorization.

## D-031A | Run 32 numerical and archive acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima lima verified archives, 127 archive entries, 122 verified internal checksum entries, 19.098 AED CLEAN diagnostic records, 19.020 valid numerical outputs, 18.725 exact pixel matches dan independently recomputed reproduction discrepancy evidence. Tidak mengulang Run 32.

## D-031B | Final RF03 reproduction disposition
- Status: APPROVED BY RESEARCHER
- Decision: Terima RF03 sebagai CLEAN_REPRODUCTION_FAILED dengan 295 valid mismatched outputs, 78 unsupported records pada 13 stacks, maximum discrepancy 234,15625 µm dan zero accepted scientific predictions. Pertahankan AED V1/V2 serta stored AEDwidth. Tidak melakukan V3, additional reproduction, tolerance amendment atau corruption evaluation.

## D-031C | RF04 and RF05 final reference closure
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan RF04 HISTORICAL_STORED_REFERENCE_ONLY dan RF05 BLOCKED_PROCEDURE_IDENTITY karena unresolved historical constant LR versus approved declining-endpoint contract. Pertahankan RF05 historical Protocol A exploratory evidence. Tidak mengotorisasi scheduler baru, RF05 fitting, MATLAB installation, model conversion atau reference recovery.

## D-031D | Corrected matched-reference numerical acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima independently matched 66/66 historical prediction-member hashes, 22 approved unique AI definitions, 420.156 CLEAN prediction records dan independently recomputed raw CLEAN MAEs dengan maximum discrepancy sekitar 1,07e-14 µm. Pertahankan historical stored references dan separate partial FM03 common-support comparison.

## D-031E | Governance and infrastructure limitations erratum
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 32 sebagai COMPLETE_WITH_DOCUMENTED_LIMITATIONS dan klasifikasikan infrastructure sebagai PARTIAL_WITH_DOCUMENTED_LIMITATIONS melalui append-only addendum. Dokumentasikan 19.098 diagnostic records versus 19.020 valid outputs, recorded partial-attempt time 2 detik, synthetic readiness limitations, missing paired vectors, actual gate/watchdog/worker limitations dan latent RF03 duplicate-CLEAN branch tanpa mengklaim branch tersebut dieksekusi.

## D-031F | Final scientific model-execution closure
- Status: APPROVED BY RESEARCHER
- Decision: Tutup seluruh M00–M08R-B scientific model-execution dan Reference Track cycles. Pertahankan 32 permanent model IDs, 13.246.128 accepted outer AI prediction records, complete/partial/provisional distinctions dan seluruh historical failure evidence. Tidak ada additional fitting, inference, recovery, HPO atau model development.

## D-031G | Exact statistical evidence and analysis preflight
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan analysis-only verification atas accepted primary Protocol B saved predictions, exact canonical pipeline fingerprints, original target identity, condition identities, image-cluster membership dan exact pairing. Koreksi TabR/TabM provisional labels, SG06 fold-specific provenance dan historical acceptance linkage tanpa mengubah historical predictions. Wajib actual executable analysis tests dan fail-closed missing/duplicate evidence checks.

## D-031H | Exact seven-endpoint statistical family
- Status: APPROVED BY RESEARCHER
- Decision: Setujui hanya C1a E06−E01 CLEAN, C1b E06−E01 mean corrupted, C2 E06−E07 mean corrupted, C3 E05−E01 mean corrupted, C4 E10−E07 model-specific worst-condition MAE difference, C5 E09−E01 mean corrupted zero-width, dan C6 B09−E01 CLEAN. Gunakan raw absolute-error differences dalam µm. RF05 contrasts tidak eligible. Tidak menambah endpoints setelah melihat resampling results.

## D-031I | Paired cluster-bootstrap statistical contract
- Status: APPROVED BY RESEARCHER
- Decision: Setujui Series-stratified paired Series+Image cluster bootstrap sebagai primary dan unstratified paired cluster bootstrap sebagai sensitivity, masing-masing 10.000 replicates, seed 42, frozen PCG64 namespaces, shared draws across endpoints, observation-pooled primary estimands dan Series-balanced secondary sensitivity. Pertahankan seluruh within-image observations, repeated stages, paired models dan frozen corruption conditions. Recompute worst-condition maxima pada setiap replicate.

## D-031J | Uncertainty and multiplicity reporting
- Status: APPROVED BY RESEARCHER
- Decision: Setujui effect-size and interval-focused analysis dengan two-sided marginal 95% percentile bootstrap intervals serta primary seven-endpoint Bonferroni-adjusted percentile intervals menggunakan alpha 0,05/7. Tidak menjalankan formal p-values, Holm testing, equivalence atau noninferiority tests. Dokumentasikan approximate coverage, extreme-tail limitations, post-selection dependence, overlapping CV training sets, conditional fixed-prediction uncertainty dan four-Series limitations.

## D-031K | Bounded M08C execution and reproducibility
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan maksimum tujuh primary endpoint definitions, dua resampling schemes, 10.000 shared draws per scheme dan 1.800 detik cumulative statistical execution. Zero new model fits/inference/predictions. Laporkan exact point estimates, intervals, per-Series and per-image descriptive effects, matched sensitivity, independent numerical verification, actual analysis source, substantive Notebook 20, figures, internal manifests dan evidence packages. Siapkan M09 consolidated manuscript plan.

## D-031L | M08C mandatory stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Tidak ada new scientific model execution, historical recovery, reference recovery, additional contrast selection, formal hypothesis testing, tolerance amendment, environment modification, final refit atau manuscript finalization. Berhenti setelah satu bounded statistical analysis cycle untuk researcher review dan exact M09 authorization.

## D-032A | Run 33 numerical scientific acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima lima verified archives, 166 archive entries, 161 independently verified internal checksum entries, 21/21 historical prediction-member hashes, 2.272.662 independently verified original absolute-error values dengan zero discrepancy, exact dataset/cluster identity, dan seluruh independently reconstructed sufficient statistics. Tidak mengulang Run 33.

## D-032B | Final statistical evidence acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima dua actual saved draw matrices dengan 20.000 total draws, 280.000 derived effect slots, 279.034 valid numerical effects, 966 correctly undefined secondary slots, seluruh tujuh primary endpoints, 28 marginal interval pairs dan tujuh Bonferroni-adjusted interval pairs. Terima independent maximum effect discrepancy sekitar 3,60e-14 µm dan maximum interval endpoint discrepancy sekitar 1,24e-14 µm. Tidak menghasilkan bootstrap draws baru.

## D-032C | Statistical interpretation and scientific closure
- Status: APPROVED BY RESEARCHER
- Decision: Terima C1a/C1b/C3/C5 adjusted interval directions serta C2/C4/C6 intervals including zero sebagai conditional internal uncertainty evidence. Pertahankan Series weighting sensitivity, post-selection dependence, overlapping CV training sets, four-Series limitations dan frozen corruption assumptions. Tidak menyatakan confirmatory statistical superiority, equivalence atau formal significance. Tutup M08C.

## D-032D | Run 33 governance and infrastructure erratum
- Status: APPROVED BY RESEARCHER
- Decision: Terima Run 33 sebagai COMPLETE_WITH_DOCUMENTED_LIMITATIONS dan infrastructure sebagai PARTIAL_WITH_DOCUMENTED_LIMITATIONS. Koreksi terminology praregistrasi menjadi endpoint specification before resampling but after descriptive outcome access. Dokumentasikan incomplete negative tests, summary-only preflight gate, copied historical interval verification table, partial recursive dependencies, missing RSS dan 9,094 detik sebagai recorded bootstrap-verification cycle time, bukan full verified statistical workflow duration. Pertahankan original historical files.

## D-032E | Final descriptive sensitivity correction
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan analysis-only correction atas C2 LOSO direction reversal, exact five-fold FM03 versus E01 common-support comparison dan corresponding primary restricted support, LOSO C5 Series-balanced effect, LOSO per-Series C4/C5, serta independent matched prediction-level verification untuk existing seven-endpoint cross-protocol sensitivity. Tidak menambah inferential endpoints atau resampling schemes.

## D-032F | Consolidated scientific evidence and reproducibility
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan read-only consolidation M00–M08C dengan exact accepted source manifests, canonical procedure fingerprints, raw/nonnegative policy, complete/partial/provisional distinctions, historical Reference Track limitations dan preserved unauthorized/rejected evidence. Recompute applicable manuscript metrics dari existing saved predictions tanpa fitting/inference baru. Pertahankan seluruh 32 permanent model IDs dan 13.246.128 accepted outer prediction records.

## D-032G | Final substantive Notebook 21
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan pembuatan notebooks/21_M09_consolidated_reproducibility_and_scientific_results.ipynb dan executed HTML export menggunakan existing analysis kernel, portable relative paths, actual prediction-level metric reconstruction, saved-draw statistical replay, independent verification dan manuscript-ready tables/figures. Tidak menghasilkan random bootstrap draws baru.

## D-032H | Literature verification and scientific narrative
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan verifikasi primary dataset/method publications, relevant model-family papers, augmentation, grouped evaluation dan cluster-bootstrap literature menggunakan authoritative existing references serta online bibliographic verification. Gunakan exact verified citations, DOI dan evidence-supported claims. Tidak mengarang novelty claims, citations atau publication status.

## D-032I | Final bilingual manuscript creation
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan pembuatan krkCMd_paper_en_v1.0.docx dan krkCMd_paper_id_v1.0.docx menggunakan existing living manuscripts dan manuscript/templates/Template_2Kolom_Elsevier.docx. Pertahankan nama dan afiliasi yang telah disepakati, struktur IMRaD, konsistensi scientific content, editable tables, figures dan verified citations. Preserve manuscript versi sebelumnya. Klasifikasikan v1.0 sebagai complete researcher-review manuscript.

## D-032J | Final publication assets and supplementary materials
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan pembuatan manuscript-ready vector/raster figures, editable tables, complete model registry supplement, detailed robustness/subgroup/statistical tables, configuration and evidence index, bibliography register, data/code availability statements, limitations register serta claim-to-evidence mapping. Tidak menyatakan engineering compliance atau external validation tanpa evidence.

## D-032K | Bounded M09 final verification and packaging
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan satu consolidated analysis-only cycle, proposed maximum 7.200 detik untuk computational reconstruction dan saved-draw replay, tanpa new model fitting, inference atau bootstrap generation. Lengkapi actual source dependencies, numerical verification, document rendering review, bilingual consistency checks, internal/external SHA-256 manifests, final researcher handoff dan reproducibility archives. General literature and manuscript editing time dicatat terpisah.

## D-032L | Final research and manuscript stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Tutup seluruh scientific and statistical execution cycles. Tidak ada additional experiments, HPO, model recovery, new contrasts, formal hypothesis tests, environment modification, final full-dataset refit, automatic Git commit/push atau journal submission. Berhenti setelah M09 untuk final researcher review dan publication decisions.

## D-033A | Run 34 archive and historical linkage acceptance
- Status: APPROVED BY RESEARCHER
- Decision: Terima enam verified archives, 125 archive entries, 119 independently verified internal checksum entries dan 152/152 actual historical prediction-member SHA-256 matches. Pertahankan seluruh existing scientific acceptance decisions dan historical prediction records.

## D-033B | Run 34 qualified closure
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan original agent-reported COMPLETE_WITH_DOCUMENTED_LIMITATIONS dan catat reviewer disposition PARTIAL_WITH_DOCUMENTED_LIMITATIONS melalui append-only addendum. Klasifikasikan kedua manuscript v1.0 sebagai MAJOR_REVISION_REQUIRED. Jangan mengubah historical Run 34 outputs.

## D-033C | Canonical scientific identity correction
- Status: APPROVED BY RESEARCHER
- Decision: Koreksi FM03 menjadi TabICLv2, RP02 menjadi SNV, RP05 menjadi raw+SNV concatenation, AU01–AU04 dan P01–P16 sesuai frozen definitions, E06 menjadi single-stream fixed50 dan E11 menjadi dual-gated V06 fixed100. Koreksi feature identifiers, permanent model registry ranges dan seluruh associated methodological claims.

## D-033D | Exact statistical endpoint and interpretation correction
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan tujuh approved endpoint definitions D-031H secara eksak, signed A-minus-B convention, existing point estimates dan uncertainty intervals. Koreksi C2/C4/C5 interpretations, C2 LOSO direction reversal dan two-dimensional Pareto objective. Hilangkan formal significance, equivalence, preregistration dan confirmatory superiority claims yang tidak didukung.

## D-033E | Numerical and provenance manuscript reconciliation
- Status: APPROVED BY RESEARCHER
- Decision: Koreksi raw/nonnegative HY03 dan SG06 findings, partial FM03 common-support results, LOSO subgroup results, FM03 G08 failure, HY03 loader failures, AED reproduction failure dan RF05 blocked procedure. Gunakan actual canonical CSV dan accepted historical evidence. Tidak melakukan scientific model execution atau new statistical resampling.

## D-033F | Literature and claim audit
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan actual bibliographic verification dan citation-to-claim correction, termasuk TabICLv2, model-family references, grouped evaluation dan cluster-bootstrap literature. Batasi novelty claims pada verified evidence. Bedakan inherited verification dari actual new source inspection.

## D-033G | Substantial bilingual manuscript revision
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan satu editorial correction cycle untuk krkCMd_paper_en_v1.1.docx dan krkCMd_paper_id_v1.1.docx dengan actual Elsevier template, complete scientific methodology, substantive discussion dan limitations. Pertahankan v1.0. Jangan menetapkan journal target atau authorship metadata tanpa researcher approval.

## D-033H | Publication asset and document layout correction
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan redesign publication diagrams, readable scientific plots, exact model labels, complete table columns, correct captions, figure references dan two-column layout. Gunakan existing numerical data. Lakukan actual visual rendering review jika existing tools tersedia, tanpa software installation.

## D-033I | Reproducibility documentation correction
- Status: APPROVED BY RESEARCHER
- Decision: Izinkan read-only source and dependency packaging, explicit Notebook 21 coverage qualification, portable evidence-location documentation dan correction of unsupported verification claims. Tidak mengulang full M09 computational cycle atau generating bootstrap draws.

## D-033J | Final M09-R editorial verification
- Status: APPROVED BY RESEARCHER
- Decision: Wajib canonical scientific fact register, comprehensive correction register, exact seven-endpoint identity audit, bilingual numerical and semantic consistency, actual citation verification, document QA dan internal/external archive integrity. Klaim yang unresolved harus dibatasi atau dikeluarkan dari manuscript.

## D-033K | Publication declaration control
- Status: APPROVED BY RESEARCHER
- Decision: Pertahankan researcher-confirmation fields untuk corresponding author, ORCID, funding, competing interests, CRediT authorship, AI-assisted writing disclosure dan data/code release scope. Tidak membuat declarations tanpa explicit researcher confirmation.

## D-033L | Final editorial stop gate
- Status: APPROVED BY RESEARCHER
- Decision: Batasi proposed Run 35 M09-R pada editorial, documentation, literature, visualization dan publication-quality corrections. Tidak ada new fitting, inference, recovery, HPO, augmentation, corruption regeneration, bootstrap generation, formal tests, environment modification, final refit, automatic Git commit/push atau journal submission. Berhenti untuk final researcher review.
