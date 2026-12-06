"""Handoff Step 2: Canonical Scientific Methodology, Numerical Evidence & Strongest Findings.

Creates in for_review/PAPER_WRITING_HANDOFF/:
  - CANONICAL_METHODS_FOR_PAPER.md
  - CANONICAL_PIPELINE_REGISTER.csv
  - CANONICAL_REPRESENTATION_AUGMENTATION_CORRUPTION_REGISTER.csv
  - METHODS_SOURCE_LINKAGE.csv
  - MASTER_RESULT_TABLE_INDEX.csv
  - PAPER_RESULTS_SUMMARY.md
  - CANONICAL_RESULT_TABLES/*.csv
  - STRONGEST_SCIENTIFIC_FINDINGS.csv
"""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
HANDOFF_DIR = REPO_ROOT / "for_review" / "PAPER_WRITING_HANDOFF"
RUN34_DIR = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"
RUN35_DIR = REPO_ROOT / "reports" / "runs" / "M09R_20261204_190524_DESKTOP-CQB09OU"
TAB_OUT = HANDOFF_DIR / "CANONICAL_RESULT_TABLES"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_canonical_methods() -> None:
    reg = yaml.safe_load((REPO_ROOT / "configs" / "model_registry.yaml").read_text(encoding="utf-8"))
    cats = reg["categories"]
    reg_lines = []
    for ck, items in cats.items():
        if isinstance(items, list):
            for m in items:
                if isinstance(m, dict) and "id" in m:
                    reg_lines.append(f"- `{m['id']}`: {m.get('name', '')} (`{ck}`, `{m.get('package', '')}`)")

    md = f"""# CANONICAL METHODS FOR PAPER (Writer-Oriented Authoritative Specification)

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
{chr(10).join(reg_lines)}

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
"""
    (HANDOFF_DIR / "CANONICAL_METHODS_FOR_PAPER.md").write_text(md, encoding="utf-8")

    # Registers
    p22 = pd.read_csv(REPO_ROOT / "manuscript" / "final" / "v1.1" / "tables" / "T3_primary_22_pipeline_results.csv")
    p22[["pipeline_id", "approved_role", "readable_name", "is_pareto_c_integrated"]].to_csv(
        HANDOFF_DIR / "CANONICAL_PIPELINE_REGISTER.csv", index=False
    )
    t4 = pd.read_csv(REPO_ROOT / "manuscript" / "final" / "v1.1" / "tables" / "T4_rep_aug_and_hy03_configs.csv")
    p_rows = [
        ("CLEAN", "Test_Condition", "None", "Original unperturbed profile"),
        ("P01_bright_m20", "Test_Condition", "-20", "Additive brightness shift -20, clip [0,255]"),
        ("P02_bright_p20", "Test_Condition", "+20", "Additive brightness shift +20, clip [0,255]"),
        ("P03_contrast_08", "Test_Condition", "0.8", "Contrast scale 0.8 around profile mean"),
        ("P04_contrast_12", "Test_Condition", "1.2", "Contrast scale 1.2 around profile mean"),
        ("P05_gnoise_5", "Test_Condition", "sigma=5", "Gaussian noise sigma=5, seed=42"),
        ("P06_gnoise_10", "Test_Condition", "sigma=10", "Gaussian noise sigma=10, seed=42"),
        ("P07_gsmooth_1", "Test_Condition", "sigma=1", "Gaussian smoothing sigma=1, mode='nearest'"),
        ("P08_bright_m40", "Test_Condition", "-40", "Additive brightness shift -40, clip [0,255]"),
        ("P09_bright_p40", "Test_Condition", "+40", "Additive brightness shift +40, clip [0,255]"),
        ("P10_contrast_06", "Test_Condition", "0.6", "Contrast scale 0.6 around profile mean"),
        ("P11_gamma_07", "Test_Condition", "gamma=0.7", "Gamma 0.7 on normalized [0,1] profile"),
        ("P12_gamma_15", "Test_Condition", "gamma=1.5", "Gamma 1.5 on normalized [0,1] profile"),
        ("P13_illum_grad_20", "Test_Condition", "[-20,+20]", "Linear illumination gradient -20 to +20"),
        ("P14_impulse_002", "Test_Condition", "p=0.02", "Salt-and-pepper impulse noise p=0.02"),
        ("P15_downsample_4", "Test_Condition", "factor=4", "4x spatial downsampling + linear interp"),
        ("P16_combined", "Test_Condition", "-15/0.85/5", "Contrast 0.85 -> brightness -15 -> gnoise 5"),
    ]
    p_df = pd.DataFrame(p_rows, columns=["code", "category", "dim", "definition"])
    pd.concat([t4, p_df], ignore_index=True).to_csv(
        HANDOFF_DIR / "CANONICAL_REPRESENTATION_AUGMENTATION_CORRUPTION_REGISTER.csv", index=False
    )

    linkage = pd.DataFrame([
        ("Dataset x1-x501 & MANwidth", "data/raw/krkCMd_table.csv", "CCCA7965..."),
        ("32-Model Registry", "configs/model_registry.yaml", sha256_file(REPO_ROOT / "configs" / "model_registry.yaml")),
        ("Representations RP00-RP05", "src/features/m07a_representations.py", sha256_file(REPO_ROOT / "src" / "features" / "m07a_representations.py")),
        ("Augmentations AU00-AU04", "src/features/m07b_augmentation.py", sha256_file(REPO_ROOT / "src" / "features" / "m07b_augmentation.py")),
        ("Corruptions P01-P16", "src/features/perturbations.py", sha256_file(REPO_ROOT / "src" / "features" / "perturbations.py")),
        ("HY03 v1.1 Architecture", "src/models/hy03_multiscale_cnn_v1_1.py", sha256_file(REPO_ROOT / "src" / "models" / "hy03_multiscale_cnn_v1_1.py")),
        ("AED Pixel Scale (6400 dpi)", "src/reference/aed_original_port_v2.py", sha256_file(REPO_ROOT / "src" / "reference" / "aed_original_port_v2.py")),
        ("M08C Cluster Statistics", "src/evaluation/m08c_cluster_statistics.py", sha256_file(REPO_ROOT / "src" / "evaluation" / "m08c_cluster_statistics.py")),
    ], columns=["method_component", "source_path", "sha256"])
    linkage.to_csv(HANDOFF_DIR / "METHODS_SOURCE_LINKAGE.csv", index=False)


def copy_tables_and_summarize() -> int:
    TAB_OUT.mkdir(parents=True, exist_ok=True)
    sources = list((RUN34_DIR / "consolidated_analysis").glob("*.csv")) + \
              list((RUN34_DIR / "final_sensitivity").glob("*.csv")) + \
              list((RUN34_DIR / "statistical_replay").glob("*.csv")) + \
              list((REPO_ROOT / "manuscript" / "final" / "v1.1" / "tables").glob("*.csv"))
    idx_rows = []
    seen = set()
    for p in sources:
        if p.name in seen:
            continue
        seen.add(p.name)
        dst = TAB_OUT / p.name
        shutil.copy2(p, dst)
        df = pd.read_csv(dst)
        idx_rows.append({
            "table_file": f"CANONICAL_RESULT_TABLES/{p.name}",
            "source_origin": str(p.relative_to(REPO_ROOT).as_posix()),
            "n_rows": len(df),
            "n_cols": df.shape[1],
            "sha256": sha256_file(dst),
        })
    pd.DataFrame(idx_rows).to_csv(HANDOFF_DIR / "MASTER_RESULT_TABLE_INDEX.csv", index=False)

    # PAPER_RESULTS_SUMMARY.md
    p22 = pd.read_csv(TAB_OUT / "T3_primary_22_pipeline_results.csv").set_index("pipeline_id")
    t7 = pd.read_csv(TAB_OUT / "T7_statistical_7endpoints.csv")
    t7p = t7[(t7["scheme"] == "STRATIFIED_SERIES_IMAGE_CLUSTER") & (t7["estimand"] == "OBSERVATION_POOLED")].set_index("endpoint_id")
    md = f"""# PAPER RESULTS SUMMARY (Full-Precision Anchors for Writing)

- **Primary 3-Fold CLEAN MAE Leader (`E01` Extra Trees Raw):** `{p22.loc['ML01__RP00__AU00','raw_clean_mae_um']:.6f} µm` (RMSE `{p22.loc['ML01__RP00__AU00','raw_clean_rmse_um']:.6f}`, CCC `{p22.loc['ML01__RP00__AU00','raw_clean_ccc']:.6f}`, MeanCorr `{p22.loc['ML01__RP00__AU00','raw_mean_corrupted_mae_um']:.6f}`, Worst `{p22.loc['ML01__RP00__AU00','raw_worst_condition_mae_um']:.6f}` on `P10_contrast_06`).
- **TabICLv2 Raw (`B09`):** CLEAN `{p22.loc['FM03__RP00__AU00','raw_clean_mae_um']:.6f} µm` (CCC `{p22.loc['FM03__RP00__AU00','raw_clean_ccc']:.6f}`), MeanCorr `{p22.loc['FM03__RP00__AU00','raw_mean_corrupted_mae_um']:.6f} µm`, Clean Neg Rate `{p22.loc['FM03__RP00__AU00','clean_neg_rate']*100:.3f}%`.
- **Primary Mean Corrupted MAE Leader (`E05` ET Raw+SNV Contrast):** CLEAN `{p22.loc['ML01__RP05__AU02','raw_clean_mae_um']:.6f} µm`, MeanCorr `{p22.loc['ML01__RP05__AU02','raw_mean_corrupted_mae_um']:.6f} µm` (`-38.32%` vs `E01`), Worst `{p22.loc['ML01__RP05__AU02','raw_worst_condition_mae_um']:.6f} µm` (`P08_bright_m40`).
- **HY03 Single Raw (`E06`, 50ep, 63,169 params):** Raw CLEAN `{p22.loc['HY03_SINGLE_RAW__RP00__AU04_UM01','raw_clean_mae_um']:.6f} µm` (NN `{p22.loc['HY03_SINGLE_RAW__RP00__AU04_UM01','nonneg_clean_mae_um']:.6f}`), Raw MeanCorr `{p22.loc['HY03_SINGLE_RAW__RP00__AU04_UM01','raw_mean_corrupted_mae_um']:.6f} µm` (`-37.38%` vs `E01`; NN `{p22.loc['HY03_SINGLE_RAW__RP00__AU04_UM01','nonneg_mean_corrupted_mae_um']:.6f}`), Clean Neg Rate `{p22.loc['HY03_SINGLE_RAW__RP00__AU04_UM01','clean_neg_rate']*100:.3f}%`.
- **Worst-Condition Leader (`E10` ET SNV Mixed):** Worst `{p22.loc['ML01__RP02__AU04','raw_worst_condition_mae_um']:.6f} µm` (`P11_gamma_07`), CLEAN `{p22.loc['ML01__RP02__AU04','raw_clean_mae_um']:.6f} µm`.
- **HY03 Dual Gated (`E11`, 100ep, 132,481 params):** Raw CLEAN `{p22.loc['HY03_DUAL_CONCAT__RP05__AU04','raw_clean_mae_um']:.6f} µm`, MeanCorr `{p22.loc['HY03_DUAL_CONCAT__RP05__AU04','raw_mean_corrupted_mae_um']:.6f} µm`, Clean Neg Rate `{p22.loc['HY03_DUAL_CONCAT__RP05__AU04','clean_neg_rate']*100:.3f}%`.
- **MultiROCKET-HYDRA (`B11` `SG06`):** Raw CLEAN `{p22.loc['SG06__RP00__AU00','raw_clean_mae_um']:.6f} µm`, Raw MeanCorr `{p22.loc['SG06__RP00__AU00','raw_mean_corrupted_mae_um']:.6f} µm` (NN `{p22.loc['SG06__RP00__AU00','nonneg_mean_corrupted_mae_um']:.6f}`), Clean Neg Rate `{p22.loc['SG06__RP00__AU00','clean_neg_rate']*100:.3f}%`.
- **M08C Stratified Observation-Pooled Endpoints (`10,000` draws):**
  - `C1a`: `{t7p.loc['C1a','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C1a','bonf_lo']:.4f}, {t7p.loc['C1a','bonf_hi']:.4f}]`)
  - `C1b`: `{t7p.loc['C1b','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C1b','bonf_lo']:.4f}, {t7p.loc['C1b','bonf_hi']:.4f}]`)
  - `C2`: `{t7p.loc['C2','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C2','bonf_lo']:.4f}, {t7p.loc['C2','bonf_hi']:.4f}]`; LOSO reverses to `-0.6388 µm`)
  - `C3`: `{t7p.loc['C3','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C3','bonf_lo']:.4f}, {t7p.loc['C3','bonf_hi']:.4f}]`)
  - `C4`: `{t7p.loc['C4','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C4','bonf_lo']:.4f}, {t7p.loc['C4','bonf_hi']:.4f}]`)
  - `C5`: `{t7p.loc['C5','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C5','bonf_lo']:.4f}, {t7p.loc['C5','bonf_hi']:.4f}]`)
  - `C6`: `{t7p.loc['C6','observed_delta_um']:+.4f}` (`99.29%` `[{t7p.loc['C6','bonf_lo']:.4f}, {t7p.loc['C6','bonf_hi']:.4f}]`)
"""
    (HANDOFF_DIR / "PAPER_RESULTS_SUMMARY.md").write_text(md, encoding="utf-8")

    # STRONGEST_SCIENTIFIC_FINDINGS.csv (10 required areas)
    findings = [
        ("FND-01", "Clean vs Corruption Trade-Off", "Unenhanced E01 (14.799 um) and B09 (14.959 um) lead CLEAN MAE but degrade >127 um under P10 0.6x contrast", "14.799 -> 39.046 MeanCorr / 132.782 P10", "E01, B02, B09 vs P01-P16", "Protocol B 3-fold (N=19,098)", "E01, B02, B09", "C1a/C1b/C3", "Clean accuracy does not predict photometric robustness", "Synthetic 1D perturbations, not physical re-imaging", "Hendrycks & Dietterich [31]", "Abstract/Results/Discussion"),
        ("FND-02", "E05 vs E01 Enhancement", "Raw+SNV + contrast aug (E05) reduces mean corrupted MAE by 38.32% (39.046 -> 24.084 um)", "C3 = -14.962 um [-20.568, -9.772]", "E05 vs E01", "Protocol B + 5-fold + LOSO", "E05, E01", "C3 entirely < 0", "Substantial synthetic robustness gain with 4.505 um clean trade-off", "Augmentation doubles fitting rows (diversity+exposure)", "Barnes [38], Yan [33]", "Abstract/Results/Discussion"),
        ("FND-03", "E06 (HY03) vs E01", "HY03 Single Raw AU04_UM01 (63,169 params, 50ep) reduces mean corrupted MAE by 37.38% (24.451 um) at +4.141 um clean cost", "C1a +4.141, C1b -14.595", "E06 vs E01", "Protocol B + LOSO", "E06, E01", "C1a > 0, C1b < 0", "Competitive custom 1D CNN under mixed augmentation", "9.195% clean negative predictions; absent 5-fold", "TSER [27]", "Abstract/Results/Discussion"),
        ("FND-04", "Conventional vs Foundation Models", "Extra Trees (14.799 um) and TabICLv2 B09 (14.959 um) perform closely on CLEAN MAE", "C6 = +0.160 um [-0.396, +0.710]", "B09 vs E01", "Protocol B + 5-fold common-support", "B09, E01", "C6 includes 0 (not equivalence)", "Conventional trees remain competitive with modern TabICLv2", "B09 Fold 0 G08 failure in 5-fold (N=15,264)", "TabICLv2 [25], Grinsztajn [20]", "Results/Discussion"),
        ("FND-05", "Representation & Augmentation Trade-offs", "Pure SNV + AU04 (E10) achieves lowest worst-condition MAE (29.770 um) but raises CLEAN MAE to 25.571 um", "Worst 29.770 vs E07 30.773 (C4=-1.003)", "E10 vs E07", "Protocol B", "E10, E07, E05", "C4 includes 0", "Removing raw intensity bounds worst-case contrast error at clean cost", "Synthetic perturbation distribution", "Barnes [38]", "Results/Discussion"),
        ("FND-06", "Zero-Width Reliability", "RealMLP Raw+SNV Noise (E09) achieves lowest MeanCorr ZW MAE vs E01 (C5 = -2.911 um) and 8.609 um CLEAN ZW", "C5 = -2.911 um [-4.413, -1.763]", "E09 vs E01", "Protocol B (ZW N=4,900)", "E09, B06, E01", "C5 entirely < 0", "Neural tabular model stabilizes zero-width predictions under noise", "Not classification accuracy or healing proof", "Holzmuller [22]", "Results/Discussion"),
        ("FND-07", "HY03 Contribution & Variants", "HY03 E06 lies on 2D Pareto frontier alongside enhanced trees, whereas Dual Gated E11 (132,481 params, 100ep) trails slightly", "E06 18.941/24.451 vs E11 20.287/26.021", "E06 vs E07/E11", "Protocol B + LOSO", "E06, E11", "C2 includes 0", "HY03 is competitive, not universally superior to enhanced Extra Trees", "E06 vs E11 differ in epochs & training policy", "None (custom)", "Results/Discussion"),
        ("FND-08", "Worst-Condition Behavior", "P10 (0.6x contrast) drives >127 um collapse in unenhanced models, whereas AU02/AU04/RP02 shift worst-case to P08/P11 at ~30-35 um", "132.782 -> 29.770-34.725 um", "Unenhanced vs Enhanced", "Protocol B", "E01, B09 vs E05, E06, E10", "Descriptive + C4", "Identifies contrast compression as primary failure mode", "Label preservation assumed", "Hendrycks [31]", "Results/Discussion"),
        ("FND-09", "LOSO Sensitivity", "Domain shift across 4 concrete Series increases absolute errors and reverses C2 (E06-E07 MeanCorr) from +0.295 to -0.639 um", "+0.2946 -> -0.6388 obs / -0.2231 SB", "3-fold vs LOSO", "Protocol B vs Protocol C", "E06, E07, E05, E01", "Descriptive sensitivity", "Model ordering is context-dependent under Series domain shift", "Only 4 concrete Series available", "Roberts [34]", "Results/Discussion"),
        ("FND-10", "Historical Reference Comparison", "Stored DLMwidth achieves 13.855 um CLEAN MAE and AEDwidth 34.054 um, but RF03 V2 repro failed and RF05 is blocked", "DLM 13.855, AED 34.054 vs E01 14.799", "RF04/RF03 vs Protocol B", "Reference Track (N=19,098)", "RF03, RF04, RF05", "Descriptive only", "Provides transparent historical context without false equivalence", "Non-equivalent provenance; no corruption runs", "Jakubowski [5,6]", "Results/Discussion"),
    ]
    pd.DataFrame(findings, columns=[
        "finding_id", "theme", "exact_claim", "numerical_evidence", "comparison_denominator",
        "protocol_population", "pipelines", "uncertainty_evidence", "scientific_significance",
        "limitations", "literature_context", "manuscript_placement",
    ]).to_csv(HANDOFF_DIR / "STRONGEST_SCIENTIFIC_FINDINGS.csv", index=False)
    return len(idx_rows)


def main() -> None:
    write_canonical_methods()
    n_tabs = copy_tables_and_summarize()
    print(json.dumps({"canonical_tables_copied": n_tabs, "findings": 10}, indent=2))


if __name__ == "__main__":
    main()
