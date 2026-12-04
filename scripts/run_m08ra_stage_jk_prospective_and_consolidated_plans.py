"""Run 31 (M08R-A) Stages J & K:
Prospective M08R-B Reference Track design, M08C Statistical Plan, and Consolidated M09 Index.
All future scientific procedures are strictly labeled PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RA_RUN.txt").read_text(encoding="utf-8").strip())
PROSP = RUN_DIR / "prospective_contracts"
FUT = RUN_DIR / "future_planning"
CONS = RUN_DIR / "consolidated_analysis_planning"


def main() -> None:
    PROSP.mkdir(parents=True, exist_ok=True)
    FUT.mkdir(parents=True, exist_ok=True)
    CONS.mkdir(parents=True, exist_ok=True)

    (PROSP / "M08RA_PROPOSED_RF03_REPRODUCTION_CONTRACT.md").write_text(
        "# Proposed RF03 Original AED Reproduction Contract\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
        "## Scope & Method\n"
        "- **Implementation:** `RF03_AED_ORIGINAL_PORT_V1` (`src/reference/aed_original_port_v1.py`, faithful port of `CrackWidthAED_VBA.txt` with `k=6`, `resolution=6400 dpi`, `3.96875 µm/px`).\n"
        "- **Stage 1:** One fixed-method clean reproduction pass on the exact `19,098` original profiles (preserving `Stage 0..5` `k=6` Gridline stack order).\n"
        "- **Stage 2:** Reconcile reproduced `CLEAN` outputs against stored `AEDwidth` (reporting exact-equality rate, max/mean/median/quantile reproduction discrepancy `new_output - AEDwidth`).\n"
        "- **Stage 3:** Conditional evaluation on the `16` frozen canonical corrupted conditions (`19,098 * 17 = 324,666` max unique predictions; reuse via matched `source_row_id` joins rather than redundant protocol reruns).\n",
        encoding="utf-8",
    )

    (PROSP / "M08RA_PROPOSED_RF04_REPRODUCTION_CONTRACT.md").write_text(
        "# Proposed RF04 Original Pretrained DLM Reproduction Contract\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (currently `BLOCKED_MATLAB_RUNTIME`)\n\n"
        "## Scope & Contingency\n"
        "- **Primary Route (requires MATLAB + Deep Learning Toolbox):** Run `CrackWidthDLM_Matlab.m` with `krknet.mat` (`501x1x1xN` raw brightness, `pi2mi=3.96875`, single precision clip `>=0`) -> max `324,666` predictions.\n"
        "- **Qualified Alternative (if MATLAB remains unavailable):** Retain `RF04_STORED_DLMWIDTH` as `Category_A_Historical_Stored_Reference` (`TRAINING_OVERLAP_DOCUMENTED`, `CORRUPTED_REFERENCE_EVIDENCE_NOT_AVAILABLE`); do not fabricate or substitute random weights.\n",
        encoding="utf-8",
    )

    (PROSP / "M08RA_PROPOSED_RF05_GROUPED_PROCEDURE.md").write_text(
        "# Proposed RF05 Grouped Scientific Procedure (Protocol B 3-Fold)\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (`RF05_FUTURE_PROCEDURE_REQUIRES_RESEARCHER_DECISION`)\n\n"
        "## Minimal Recommended Scope\n"
        "- **Protocol:** Primary 3-fold `protocol_b_primary_grouped_3fold.csv` only (5-fold & LOSO deferred by default).\n"
        "- **Architecture:** `RF05_DLM_RETRAIN_ADAPTER_V1` (15-layer 1D-CNN, `70,113` params, training-only scalar zero-center `X - mean_train`, target `y_um / 3.96875`, SGDM `lr=1e-3..1e-5`, `momentum=0.9`, `batch_size=128`).\n"
        "- **Open Researcher Decision:** Fixed `50` epochs (`3` primary fits) vs grouped inner-monitor early stopping (additional monitor training stages must be counted explicitly).\n"
        "- **Caps:** `1` pipeline definition, `3` primary fits, `51` fold-condition evaluations, `324,666` predictions.\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"method": "RF03", "metric": "reproduction_diff_vs_stored_clean_um", "proposed_tolerance": "EXACT_INTEGER_PIXEL_OR_RESEARCHER_DEFINED", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"method": "RF04", "metric": "reproduction_diff_vs_stored_clean_um", "proposed_tolerance": "FLOAT32_OR_BLOCKED_MATLAB_RUNTIME", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"method": "RF05", "metric": "reload_discrepancy_um", "proposed_tolerance": "1e-4_um_CONSISTENT_WITH_PYTORCH", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
    ]).to_csv(PROSP / "M08RA_PROPOSED_REFERENCE_NUMERICAL_CRITERIA.csv", index=False)

    pd.DataFrame([
        {"permanent_id": "RF03", "protocol": "Fixed-method matched 19,098 (Clean + P01-P16)", "max_fits": 0, "max_evals": 17, "max_predictions": 324666, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"permanent_id": "RF04", "protocol": "Fixed pretrained (if MATLAB unblocked) else Stored-only", "max_fits": 0, "max_evals": 17, "max_predictions": 324666, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"permanent_id": "RF05", "protocol": "Primary 3-fold Protocol B only", "max_fits": 3, "max_evals": 51, "max_predictions": 324666, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
    ]).to_csv(FUT / "M08RA_PROPOSED_REFERENCE_SCIENTIFIC_ROSTER.csv", index=False)

    (FUT / "M08RA_PROPOSED_REFERENCE_COMPUTE_PLAN.yaml").write_text(
        "status: PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION\n"
        "estimates:\n"
        "  rf03_clean_and_corrupted_sec: 120\n"
        "  rf04_blocked_unless_matlab_installed: true\n"
        "  rf05_3fold_fit_and_eval_sec: 1800\n"
        "  independent_scoring_and_packaging_sec: 300\n"
        "proposed_ceilings:\n"
        "  per_attempt_sec: 1800\n"
        "  cumulative_sec: 5400\n",
        encoding="utf-8",
    )

    (FUT / "M08RA_PROPOSED_REFERENCE_INTEGRATION_POLICY.md").write_text(
        "# Proposed Reference Integration Policy (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Category A:** Historical stored references (`AEDwidth`, `DLMwidth`).\n"
        "- **Category B:** Verified original fixed-method reproduction (`RF03` port / native).\n"
        "- **Category C:** Original pretrained artifact with qualified training provenance (`RF04`).\n"
        "- **Category D:** Controlled architecture-based grouped retraining (`RF05` 3-fold).\n"
        "- **Category E:** Accepted grouped AI benchmark (`M08A–M08B2`).\n"
        "- **Category F:** Provisional or incomplete evidence.\n"
        "Do not merge incompatible evidence categories into one unrestricted leaderboard.\n",
        encoding="utf-8",
    )

    (FUT / "M08RA_PROPOSED_M08C_STATISTICAL_PLAN.md").write_text(
        "# Proposed M08C Cluster-Aware Statistical Analysis Plan\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (no inferential analysis executed in Run 31)\n\n"
        "- **Primary Population:** Complete accepted 3-fold Protocol B (`19,098` observations, `36` `Series+Image` clusters, `3,183` physical `Gridline` groups, `6` repeated stages/Gridline, `4` measurement Series).\n"
        "- **Estimands:** Observation-pooled, Series-balanced, Zero-width, and Positive-width mean paired `Delta AE` (Clean & Mean Corrupted across fixed 16 conditions).\n"
        "- **Uncertainty:** Paired `Series+Image` cluster bootstrap (`B=2000`, fixed seed; compare unstratified vs Series-stratified resampling, acknowledging 36 clusters & 4 Series cannot generalize to an unlimited external Series population, and post-selection dependence limits confirmatory claims).\n"
        "- **Multiplicity:** Holm-Bonferroni adjustment within prespecified primary contrast family.\n"
        "- **LOSO (`M08B2`):** Report per-Series, observation-pooled, Series-balanced, and worst-Series descriptive differences only (4 Series too few for row-level or external Series bootstrap inference).\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"contrast_id": "C1", "pipeline_a": "E06 (HY03 Single)", "pipeline_b": "E01 (ET Raw)", "endpoints": "Clean MAE tradeoff & Mean Corrupted MAE", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C2", "pipeline_a": "E06 (HY03 Single)", "pipeline_b": "E07 (ET Mixed)", "endpoints": "Competitive augmented pipelines", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C3", "pipeline_a": "E05 (ET Contrast)", "pipeline_b": "E01 (ET Raw)", "endpoints": "Enhancement tradeoff", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C4", "pipeline_a": "E10 (ET SNV Mixed)", "pipeline_b": "E07 (ET Mixed)", "endpoints": "Representation under mixed aug", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C5", "pipeline_a": "E09 (RealMLP Noise)", "pipeline_b": "E01 (ET Raw)", "endpoints": "Zero-width reliability", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C6", "pipeline_a": "B09 (TabICLv2)", "pipeline_b": "E01 (ET Raw)", "endpoints": "Clean accuracy comparison", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
    ]).to_csv(FUT / "M08RA_PROPOSED_PRIMARY_STATISTICAL_CONTRASTS.csv", index=False)

    pd.DataFrame([
        {"milestone": "M00", "run_id": "M00 (baseline)", "category": "Historical", "coverage": "Initial baseline", "available": True},
        {"milestone": "M04A/B", "run_id": "M04A_20261126_145808_DESKTOP-CQB09OU / M04B_20261127_164911_DESKTOP-CQB09OU", "category": "Screening", "coverage": "Model screening", "available": True},
        {"milestone": "M05C", "run_id": "M05C_20261130_113526_DESKTOP-CQB09OU", "category": "HPO & Frozen Configs", "coverage": "Frozen configs", "available": True},
        {"milestone": "M06/M06B", "run_id": "M06_20261130_182450_DESKTOP-CQB09OU / M06B_20261130_205136_DESKTOP-CQB09OU", "category": "Comparative Robustness", "coverage": "CLOSED_WITH_DOCUMENTED_LIMITATIONS", "available": True},
        {"milestone": "M07A-D", "run_id": "M07A..M07D", "category": "Track II Enhancement", "coverage": "CLOSED (HY03 v1.1 & augmentation attribution)", "available": True},
        {"milestone": "M08A/AC/AFR", "run_id": "M08A / M08AC / M08AFR", "category": "Primary 3-Fold Protocol B", "coverage": "22/22 complete (7,142,652 rows)", "available": True},
        {"milestone": "M08B1/B1R", "run_id": "M08B1_20261203_163201_DESKTOP-CQB09OU / M08B1R_20261204_012925_DESKTOP-CQB09OU", "category": "5-Fold Sensitivity", "coverage": "10/12 complete + 4/5 FM03 (3,506,148 rows)", "available": True},
        {"milestone": "M08B2", "run_id": "M08B2_20261204_020217_DESKTOP-CQB09OU", "category": "Protocol C LOSO", "coverage": "8/8 complete (2,597,328 rows)", "available": True},
        {"milestone": "M08R-A", "run_id": RUN_DIR.name, "category": "Reference Provenance & Stored Ref", "coverage": "19,098 stored AED/DLM + synthetic readiness", "available": True},
    ]).to_csv(CONS / "M08RA_CONSOLIDATED_EVIDENCE_INDEX.csv", index=False)

    (CONS / "M08RA_PROPOSED_M09_NOTEBOOK_PLAN.md").write_text(
        "# Proposed M09 Consolidated Analysis Notebook Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "Sections: Dataset Audit -> Model Registry -> Evaluation Protocols -> HPO Summary -> Representation & Augmentation -> Custom HY03 -> Primary 3-Fold Benchmark -> 5-Fold Sensitivity -> LOSO -> Original Reference Evidence -> M08C Statistical Analysis -> Consolidated Tables & Figures -> Limitations & Reproducibility Index.\n",
        encoding="utf-8",
    )

    (FUT / "M08RA_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Researcher Authorization Required for Next Milestone\n\n"
        "1. Authorize **M08R-B** scope: `RF03` faithful port reproduction (`19,098 x 17 = 324,666`), `RF04` contingency (keep stored-only while MATLAB unavailable), and `RF05` 3-fold Protocol B (`fixed 50 epochs` vs `grouped monitor`).\n"
        "2. Approve prospective reproduction numerical tolerances.\n"
        "3. Authorize **M08C** cluster-aware statistical analysis (`C1–C6` + reference contrasts).\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": "STAGES_J_K_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
