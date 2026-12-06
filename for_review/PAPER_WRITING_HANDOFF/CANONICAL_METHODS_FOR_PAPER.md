# CANONICAL METHODS FOR PAPER (Writer-Oriented Authoritative Specification)

> **Source Authority:** Derived strictly from frozen source implementations, `configs/model_registry.yaml`, `data/raw/krkCMd_table.csv`, and approved decisions `D-001–D-033L`.

## 1. Dataset Origin, Acquisition & Hierarchical Contract
- **Dataset:** `krkCMd_table.csv` (Zenodo `14568863`; Jakubowski & Tomczak, 2025, *Scientific Data* 12:165, `10.1038/s41597-025-04485-z`).
- **SHA-256:** `CCCA7965B225F77D35567573BB557A6E0476122C381E14AB1BDA898DF9F9B909`
- **Acquisition & Physical Scale:** Flatbed optical scans at `6,400 dpi` (`25.4 / 6400 * 1000 = 3.96875 µm/px` verified in `src/reference/aed_original_port_v2.py`).
- **Dimensions:** `N = 19,098` gridline intensity profiles, `510` columns.
- **Inputs:** `501` spatial brightness features `x1–x501` (grayscale intensity `0–255`). These are 1D spatial brightness profiles, NOT wavelength spectra or time series.
- **Target:** `MANwidth` (µm, `0.00–813.5938 µm`), a manual optical measurement reference (subject to human measurement uncertainty). Contains `4,900` exact zero-width (`MANwidth = 0 µm`) and `14,198` positive-width (`MANwidth > 0 µm`) observations.
- **Historical Reference Columns (Excluded from AI Inputs):** `AEDwidth` (`RF03`) and `DLMwidth` (`RF04`).
- **Hierarchy:** `4` concrete Series (`CMd_0.23_20mths`: `5,844` / `8` images; `CMd_0.23_2mths`: `3,936` / `8` images; `CMd_0.28_20mths`: `2,292` / `4` images; `CMd_0.28_2mths`: `7,026` / `16` images), `36` `Series+Image` groups, `3,183` `Series+Image+Gridline` groups, and `6` healing Stages (`1–6`) per Gridline.

## 2. Permanent 32-Model Registry (`configs/model_registry.yaml`)
- `ML01`: Extra Trees (`classical_boosting`, `scikit-learn`)
- `ML02`: Random Forest (`classical_boosting`, `scikit-learn`)
- `ML03`: HistGradientBoosting (`classical_boosting`, `scikit-learn`)
- `ML04`: XGBoost (`classical_boosting`, `xgboost`)
- `ML05`: LightGBM (`classical_boosting`, `lightgbm`)
- `ML06`: CatBoost (`classical_boosting`, `catboost`)
- `ML07`: SVR RBF (`classical_boosting`, `scikit-learn`)
- `DL01`: MLP (`tabular_deep_learning`, `scikit-learn (prototype); torch (target)`)
- `DL02`: FT-Transformer (`tabular_deep_learning`, `torch, rtdl-num-embeddings`)
- `DL03`: RealMLP (`tabular_deep_learning`, `torch, pytabkit`)
- `DL04`: TabR (`tabular_deep_learning`, `torch, faiss-cpu`)
- `DL05`: TabM (`tabular_deep_learning`, `torch, tabm, rtdl-num-embeddings`)
- `FM01`: TabPFN-3.5 (`tabular_foundation_models`, `tabpfn`)
- `FM02`: TabPFN-3.5-Fast (`tabular_foundation_models`, `tabpfn`)
- `FM03`: TabICLv2 (`tabular_foundation_models`, `tabicl, torch`)
- `FM04`: TabDPT (`tabular_foundation_models`, `tabdpt, torch`)
- `SG01`: Vanilla 1D-CNN (`spatial_signal_regression`, `torch`)
- `SG02`: ResNet-1D (`spatial_signal_regression`, `aeon, tensorflow (or custom torch)`)
- `SG03`: InceptionTime Regression (`spatial_signal_regression`, `aeon, tensorflow`)
- `SG04`: LITETime Regression (`spatial_signal_regression`, `aeon, tensorflow`)
- `SG05`: ROCKET Regression (`spatial_signal_regression`, `aeon, numba`)
- `SG06`: MultiROCKET-HYDRA Regression (`spatial_signal_regression`, `aeon, numba, torch (soft dependency)`)
- `HY01`: SNV + CatBoost (`custom_hybrid_approaches`, `catboost, numpy`)
- `HY02`: Derivative + Extra Trees (`custom_hybrid_approaches`, `scikit-learn, scipy`)
- `HY03`: Dual-stream multiscale CNN (`custom_hybrid_approaches`, `torch`)
- `HY04`: CNN + CatBoost (`custom_hybrid_approaches`, `torch, catboost`)
- `HY05`: Robust stacking ensemble (`custom_hybrid_approaches`, `scikit-learn, catboost, aeon`)
- `RF01`: Dummy Mean (`reference_benchmarks`, `scikit-learn`)
- `RF02`: Linear Regression (`reference_benchmarks`, `scikit-learn`)
- `RF03`: AED original (`reference_benchmarks`, `numpy, scipy`)
- `RF04`: DLM pretrained (`reference_benchmarks`, `matlab / torch`)
- `RF05`: DLM retrained (`reference_benchmarks`, `torch`)

- **Primary Participation:** Only `14` distinct permanent model IDs participated in the `22` unique primary Protocol B pipelines (`E01 = B01` and `E02 = B04` are canonical aliases).
- **Mandatory Corrections vs v1.0:** `FM03 = TabICLv2` (not TabPFN; `FM01/FM02` are separate TabPFN-3.5 candidates with licensing blockers); `SG06 = MultiROCKET-HYDRA Regression` (not a CNN); `DL01–DL05` (`5`), `SG01–SG06` (`6`), `HY01–HY05` (`5`), `RF01–RF05` (`5`).

## 3. Screening, HPO & Evaluation Protocols
- **Protocol A (Historical Exploratory):** `12,216 / 3,060 / 3,822` grouped by `Series+Image+Gridline` (image-level overlap remained; test split previously accessed during development).
- **Screening & HPO (`M04–M05C`):** `23` initially screened actual-data candidates; `95` authorized HPO configuration slots (`92` completed evaluations, `3` duplicate/reused slots — not all `95` were newly trained Optuna trials).
- **Protocol B Primary (3-Fold Grouped CV):** Grouped by `Series+Image` (`6,246 / 6,444 / 6,408` held-out rows; `66` outer slots; `22` complete unique pipelines; `7,142,652` prediction rows).
- **Protocol B 5-Fold Sensitivity (`M08B1/B1-R`):** `3,834 / 3,828 / 3,816 / 3,786 / 3,834` held-out rows (`10` complete pipelines + partial `FM03` `4/5` folds after `Fold 0 FAILED_G08` `0.1241 > 0.10 µm` + no accepted `E06` due to `5` original loader failures and schema recovery failure).
- **Protocol C LOSO (`M08B2`):** `4`-Series Leave-One-Series-Out (`8` complete pipelines, `32` slots, `2,597,328` rows).
- **Leakage Qualification:** Grouping by `Series+Image` prevents within-fold image leakage, but does NOT establish independent external validation or eliminate dataset-level model-selection dependence.

## 4. Frozen Representations (`RP00–RP05`), Augmentations (`AU00–AU04`) & Corruptions (`P01–P16`)
- **Representations (`src/features/m07a_representations.py`):**
  - `RP00`: Raw spatial intensity (`501`).
  - `RP01`: Per-profile mean centering (`501`).
  - `RP02`: Per-profile Standard Normal Variate `SNV(x) = (x - mean(x)) / max(std(x, ddof=0), 1e-8)` (`501`; NOT gradient norm).
  - `RP03`: First spatial derivative `np.gradient(x, 1.0, axis=1, edge_order=1)` (`501`).
  - `RP04`: Gaussian smoothing (`sigma=1.0`, `mode='nearest'`, `truncate=4.0`) + first derivative (`501`).
  - `RP05`: Concatenation `[RP00(x), RP02(x)]` (`1,002` features; retains raw brightness/contrast alongside SNV; NO L2 normalization, NO first derivatives).
- **Training-Only Augmentations (`src/features/m07b_augmentation.py`):** Deterministic `PCG64` (`SeedSequence([42, 70018, fold_id, policy_idx, component_idx])`), `2x` fitting expansion (`1x` original + `1x` augmented, target `MANwidth` unchanged, NO blur):
  - `AU00`: None. `AU01`: Brightness offset `U[-40, 40]`. `AU02`: Contrast scale `U[0.6, 1.4]` around profile mean. `AU03`: Gaussian noise `sigma U[0, 10]`. `AU04`: `contrast -> brightness -> noise -> single clip [0, 255]`.
- **Synthetic Test Corruptions (`src/features/perturbations.py`):** `CLEAN` + `16` deterministic stress tests `P01–P16` (`P01/P02` bright `±20`, `P03/P04` contrast `0.8/1.2`, `P05/P06` gnoise `5/10`, `P07` gsmooth `sigma=1`, `P08/P09` bright `±40`, `P10` contrast `0.6`, `P11/P12` gamma `0.7/1.5`, `P13` illum gradient `±20`, `P14` impulse `p=0.02`, `P15` downsample `4x`, `P16` combined `-15 / 0.85 / sigma=5`), assuming label preservation.

## 5. HY03 v1.1 Architecture & Training Contract (`src/models/hy03_multiscale_cnn_v1_1.py`)
- **Common Branch (`61,056` trainable params):** Input `B×1×501` -> 3 parallel standard `Conv1d` stems (`k=3, 7, 15`, `1->16`, **`dilation=1`**, `GELU`) -> concat `B×48×501` -> `Conv1d(48->64, k=5, GELU)` -> `MaxPool1d(k=2, s=2)` (`250`) -> `Conv1d(64->64, k=3, GELU)` -> fixed non-trainable `[250, 8]` `FixedLengthAdaptiveAvgPool1d` buffer (`256` nonzeros of `1/32`) -> `Flatten(512)` -> `Linear(512->64, GELU)`.
- **Variants:**
  - `E06` (Single-stream Raw + `AU04_UM01`, fixed `50` epochs): `64 -> 32 -> 1`, **`63,169`** trainable params.
  - Dual Concatenation (`V04/V05`): `128 -> 32 -> 1`, `126,273` trainable params.
  - `E11` (`V06` Dual Gated + `AU04`, fixed `100` epochs; display alias `DUAL_CONCAT`): `g = sigmoid(FC128->64([h_raw, h_snv]))`, `h = g*h_raw + (1-g)*h_snv`, `64 -> 32 -> 1`, **`132,481`** trainable params.
- **Training Contract:** CUDA FP32, `AdamW` (`lr=0.001`, `wd=1e-4`, `betas=(0.9, 0.999)`, `eps=1e-8`), batch size `128`, seed `42`, training-only target standardization, MSE loss, no dropout, no BatchNorm, no early stopping.

## 6. Metrics, Reference Track & Statistical Endpoints (`D-031H`)
- **Primary Metrics:** Raw predictions (`MAE`, `RMSE`, `Lin's CCC`); separate post-hoc `y_nn = max(0, y_raw)`.
- **Historical Reference Track:** Descriptive stored `AEDwidth` (`RF03`) and `DLMwidth` (`RF04`); prospective `RF03` V2 CLEAN reproduction failed (`295` mismatches, `78` unsupported, max `234.15625 µm`); `RF05` blocked (`BLOCKED_PROCEDURE_IDENTITY`).
- **Seven Exact Endpoints (`Delta = objective(A) - objective(B)`, raw µm, `10,000` Series-stratified + `10,000` unstratified paired image-cluster draws, `95%` marginal & `99.29%` Bonferroni percentile CIs, NO formal p-values or equivalence margins):**
  - `C1a`: `E06 - E01` (`CLEAN MAE`)
  - `C1b`: `E06 - E01` (`Mean Corrupted MAE`)
  - `C2`: `E06 - E07` (`Mean Corrupted MAE`)
  - `C3`: `E05 - E01` (`Mean Corrupted MAE`)
  - `C4`: `E10 - E07` (`Model-specific Worst-Condition MAE`)
  - `C5`: `E09 - E01` (`Mean Corrupted Zero-Width MAE`)
  - `C6`: `B09 - E01` (`CLEAN MAE`)
