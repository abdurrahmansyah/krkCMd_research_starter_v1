"""Run 33 (M08C) Stages A, B, C, D:
Run directory, Run 32 formal closure, historical provenance corrections,
dataset/split/36-cluster/17-condition identity verification, and exact 2,272,662-row pairing.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import socket
import sys
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
MANIFEST_3F = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv"
RUN32_DIR = REPO_ROOT / "reports" / "runs" / "M08RB_20261204_110854_DESKTOP-CQB09OU"

STAT_PIPELINES = [
    ("E01/B01", "ML01", "ML01__RP00__AU00"),
    ("E05", "ML01", "ML01__RP05__AU02"),
    ("E06", "HY03", "HY03_SINGLE_RAW__RP00__AU04_UM01"),
    ("E07", "ML01", "ML01__RP05__AU04"),
    ("E09", "DL03", "DL03__RP05__AU03"),
    ("E10", "ML01", "ML01__RP02__AU04"),
    ("B09", "FM03", "FM03__RP00__AU00"),
]

CONDITIONS_17 = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]


def create_run_dir() -> Path:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_dir = REPO_ROOT / "reports" / "runs" / f"M08C_{ts}_{host}"
    for sub in [
        "governance", "historical_closure", "historical_provenance", "source_snapshots",
        "evidence_identity", "statistical_contract", "statistical_inputs", "analysis_source",
        "tests", "preflight", "persistent_ledger", "resampling_draws", "bootstrap_results",
        "uncertainty_intervals", "descriptive_sensitivity", "independent_verification",
        "scientific_interpretation", "figures", "notebook", "m09_planning", "handoff",
    ]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "reports" / "runs" / "LATEST_M08C_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    return run_dir


def run_stages_ab(run_dir: Path) -> None:
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "historical_closure" / "M08C_ENVIRONMENT_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_dir.name, "phase": "before", "environments": env_before}, indent=2),
        encoding="utf-8",
    )

    protected = [
        REPO_ROOT / "AGENT.md",
        REPO_ROOT / "configs" / "model_registry.yaml",
        RAW_CSV,
        MANIFEST_3F,
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat",
        REPO_ROOT / "src" / "reference" / "aed_original_port_v1.py",
        REPO_ROOT / "src" / "reference" / "aed_original_port_v2.py",
        RUN32_DIR / "persistent_ledgers" / "m08rb_scientific_budget.sqlite",
        RUN32_DIR / "persistent_ledgers" / "m08rb_synthetic_budget.sqlite",
    ]
    pd.DataFrame([
        {"path": str(p), "exists": p.exists(), "size_bytes": p.stat().st_size if p.exists() else None, "sha256": sha256_file(p) if p.exists() else None}
        for p in protected
    ]).to_csv(run_dir / "historical_closure" / "M08C_PROTECTED_FILE_REGISTER.csv", index=False)

    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    idx = dec_txt.find("## D-031A")
    (run_dir / "governance" / "M08C_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M08C Exact Researcher Authorization (D-031A–D-031L)\n\nStatus: `APPROVED BY RESEARCHER`\n\n" + dec_txt[idx:].strip() + "\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08C_RUN32_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# M08C Run 32 Researcher Acceptance Addendum\n\n"
        "- **Run 32 ID:** `M08RB_20261204_110854_DESKTOP-CQB09OU`\n"
        "- **Overall Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Infrastructure Status:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Archives:** `5` ZIPs (`127` entries, `122` verified internal checksums)\n"
        "- **Accepted RF03 Diagnostic:** `19,098` records (`19,020` valid, `18,725` exact pixel match, `295` valid mismatch, `78` unsupported on `13` stacks, `max_abs_diff = 234.15625 µm`, `0` accepted)\n"
        "- **Accepted Corrected Matched:** `66/66` member hashes, `22` unique AI definitions, `420,156` CLEAN records\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08C_RUN32_INFRASTRUCTURE_AND_TERMINOLOGY_ERRATUM.md").write_text(
        "# M08C Run 32 Infrastructure & Terminology Erratum (D-031E)\n\n"
        "1. `19,098` AED records are diagnostic records (`19,020` valid numerical outputs; `78` unsupported sentinel/NaN records).\n"
        "2. Recorded scientific time `2.0 s` is partial-attempt timing.\n"
        "3. `4` synthetic jobs finalized; `RF05` synthetic readiness used limited epochs.\n"
        "4. Latent `RF03` success branch included `CLEAN` in continuation loop (never executed because `CLEAN` gate failed).\n"
        "5. `RF05` blocked before scientific fitting (`BLOCKED_PROCEDURE_IDENTITY`).\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08C_FINAL_REFERENCE_TRACK_CLOSURE.md").write_text(
        "# Final Reference Track Closure (`CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`)\n\n"
        "- `RF03`: `CLEAN_REPRODUCTION_FAILED` (`D-031B`)\n"
        "- `RF04`: `HISTORICAL_STORED_REFERENCE_ONLY` (`D-031C`)\n"
        "- `RF05`: `BLOCKED_PROCEDURE_IDENTITY` (`D-031C`)\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08C_FINAL_SCIENTIFIC_EXECUTION_CLOSURE.md").write_text(
        "# Final Scientific Model-Execution Closure (`D-031F`)\n\n"
        "All `M00–M08R-B` scientific model-execution cycles are formally **CLOSED**. `32` permanent model IDs preserved; `13,246,128` accepted outer AI prediction rows across `19,098` original observations.\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"protocol": "Primary 3-fold Protocol B", "complete_pipelines": "22/22", "accepted_rows": 7142652},
        {"protocol": "5-fold sensitivity", "complete_pipelines": "10/12 + FM03 4/5", "accepted_rows": 3506148},
        {"protocol": "Protocol C LOSO", "complete_pipelines": "8/8", "accepted_rows": 2597328},
        {"protocol": "Total Accepted Outer AI Records", "complete_pipelines": "N/A", "accepted_rows": 13246128},
    ]).to_csv(run_dir / "historical_closure" / "M08C_FINAL_ACCEPTED_OUTER_EVIDENCE_REGISTER.csv", index=False)


def run_stages_cd(run_dir: Path) -> None:
    p_dir = run_dir / "historical_provenance"
    e_dir = run_dir / "evidence_identity"

    # Copy authoritative 22-definition & exclusion registers from Run 32
    app_22 = pd.read_csv(RUN32_DIR / "corrected_matched_analysis" / "M08RB_APPROVED_AI_DEFINITION_REGISTER.csv")
    app_22.to_csv(e_dir / "M08C_APPROVED_AI_DEFINITION_REGISTER.csv", index=False)
    allow_all = pd.read_csv(RUN32_DIR / "corrected_matched_analysis" / "M08RB_ACCEPTED_PREDICTION_SOURCE_ALLOWLIST.csv")
    allow_all.to_csv(p_dir / "M08C_ACCEPTED_PREDICTION_SOURCE_ALLOWLIST.csv", index=False)
    pd.read_csv(RUN32_DIR / "corrected_matched_analysis" / "M08RB_UNAUTHORIZED_EVIDENCE_EXCLUSION_REGISTER.csv").to_csv(
        p_dir / "M08C_UNAUTHORIZED_EVIDENCE_EXCLUSION_REGISTER.csv", index=False
    )

    # Filter exact 7 statistical pipelines x 3 folds = 21 files
    stat_pids = {pid for _, _, pid in STAT_PIPELINES}
    stat_allow = allow_all[allow_all["pipeline_id"].isin(stat_pids)].copy().reset_index(drop=True)
    assert len(stat_allow) == 21, f"Expected 21 statistical files, got {len(stat_allow)}"
    stat_allow.to_csv(p_dir / "M08C_STATISTICAL_PREDICTION_SOURCE_ALLOWLIST.csv", index=False)

    (p_dir / "M08C_HISTORICAL_PROVENANCE_ERRATUM.md").write_text(
        "# M08C Historical Provenance Corrections (D-031G)\n\n"
        "- **TabR (`DL04`) & TabM (`DL05`):** Retain `PROVISIONAL_MATCHING_DEFINITION` provenance (not fully procedure-verified).\n"
        "- **SG06:** Fold 0 = Run 27 (`M08AFR`) recovery; Folds 1 & 2 = original Run 23 (`M08A`) accepted evidence.\n"
        "- **HY03:** Permanent ID `HY03` (`E06` = Single Raw fixed 50 epochs; `E11` = V06 gated fixed 100 epochs).\n"
        "- **FM03:** Context-reconstruction provenance (`0.10 µm` criterion) + pretraining-overlap uncertainty.\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"pipeline_id": "DL04__RP00__AU00", "fold": "0,1,2", "classification": "PROVISIONAL_HISTORICAL_PROCEDURE"},
        {"pipeline_id": "DL05__RP00__AU00", "fold": "0,1,2", "classification": "PROVISIONAL_HISTORICAL_PROCEDURE"},
        {"pipeline_id": "SG06__RP00__AU00", "fold": "0", "classification": "RUN27_RECOVERY_VERIFIED_AND_ACCEPTED"},
        {"pipeline_id": "SG06__RP00__AU00", "fold": "1,2", "classification": "ORIGINAL_RUN23_ACCEPTED_EVIDENCE"},
        {"pipeline_id": "FM03__RP00__AU00", "fold": "0,1,2", "classification": "RUN27_CONTEXT_RECONSTRUCTION_VERIFIED_AND_ACCEPTED"},
        {"pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "fold": "0,1,2", "classification": "ORIGINAL_RUN23_ACCEPTED_EVIDENCE"},
        {"pipeline_id": "HY03_DUAL_CONCAT__RP05__AU04", "fold": "0,1,2", "classification": "PROVISIONAL_DEFINITION_MATCH_PROCEDURE_UNRESOLVED"},
    ]).to_csv(p_dir / "M08C_HISTORICAL_FOLD_PROVENANCE_REGISTER.csv", index=False)

    # Dataset, split, 36-cluster & 17-condition identity
    raw_df = pd.read_csv(RAW_CSV)
    raw_sha = sha256_file(RAW_CSV)
    assert raw_sha == "ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909"
    assert len(raw_df) == 19098 and raw_df.shape[1] == 510
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)

    man_df = pd.read_csv(MANIFEST_3F)
    man_sha = sha256_file(MANIFEST_3F)
    assert man_sha == "6c4c73640447a90ca69e36b27635504cb2c525d43b1fb18de59c9ea27488ca6a"
    fold_col = "fold" if "fold" in man_df.columns else [c for c in man_df.columns if "fold" in c.lower()][0]
    sid_col = "source_row_id" if "source_row_id" in man_df.columns else "row_id"
    if sid_col not in man_df.columns:
        man_df["source_row_id"] = np.arange(len(man_df), dtype=np.int64)
        sid_col = "source_row_id"
    fold_map = man_df.set_index(sid_col)[fold_col]
    raw_df["protocol_b_fold"] = fold_map.loc[raw_df["source_row_id"]].to_numpy(dtype=np.int64)

    (e_dir / "M08C_DATASET_IDENTITY_VERIFICATION.json").write_text(
        json.dumps({
            "sha256": raw_sha,
            "n_obs": 19098,
            "n_cols": 510,
            "zero_width": int((raw_df["MANwidth"] == 0).sum()),
            "positive_width": int((raw_df["MANwidth"] > 0).sum()),
            "series_counts": {str(k): int(v) for k, v in raw_df["Series"].value_counts().sort_index().items()},
        }, indent=2),
        encoding="utf-8",
    )
    (e_dir / "M08C_SPLIT_IDENTITY_VERIFICATION.json").write_text(
        json.dumps({
            "sha256": man_sha,
            "fold_counts": {str(k): int(v) for k, v in raw_df["protocol_b_fold"].value_counts().sort_index().items()},
        }, indent=2),
        encoding="utf-8",
    )

    # Canonical 36 Series+Image clusters
    cluster_rows = []
    membership_rows = []
    for c_idx, ((ser, img), g) in enumerate(raw_df.groupby(["Series", "Image"], sort=True)):
        folds = g["protocol_b_fold"].unique().tolist()
        assert len(folds) == 1, f"Cluster ({ser}, {img}) spans multiple folds: {folds}"
        sids = sorted(g["source_row_id"].tolist())
        cluster_rows.append({
            "cluster_index": c_idx,
            "Series": ser,
            "Image": int(img),
            "composite_id": f"{ser}__img_{int(img):02d}",
            "protocol_b_fold": int(folds[0]),
            "n_obs": len(g),
            "n_gridlines": int(g["Gridline"].nunique()),
            "n_zero_width": int((g["MANwidth"] == 0).sum()),
            "n_positive_width": int((g["MANwidth"] > 0).sum()),
            "source_row_sha256": hashlib.sha256(",".join(str(x) for x in sids).encode("utf-8")).hexdigest(),
        })
        for sid in sids:
            membership_rows.append({"source_row_id": int(sid), "cluster_index": c_idx, "Series": ser, "Image": int(img)})
    assert len(cluster_rows) == 36
    pd.DataFrame(cluster_rows).to_csv(e_dir / "M08C_CLUSTER_REGISTER.csv", index=False)
    pd.DataFrame(membership_rows).to_csv(e_dir / "M08C_CLUSTER_MEMBERSHIP_REGISTER.csv", index=False)

    pd.DataFrame([{"condition_index": i, "condition_id": c, "is_clean": c == "CLEAN"} for i, c in enumerate(CONDITIONS_17)]).to_csv(
        e_dir / "M08C_CONDITION_IDENTITY_REGISTER.csv", index=False
    )

    # Verify exact 2,272,662-row pairing across all 7 pipelines x 17 conditions x 19,098 rows
    man_target = raw_df.set_index("source_row_id")["MANwidth"].astype(np.float64)
    total_rows = 0
    for _, _, pid in STAT_PIPELINES:
        sub_allow = stat_allow[stat_allow["pipeline_id"] == pid].sort_values("fold")
        parts = []
        for _, ar in sub_allow.iterrows():
            fpath = REPO_ROOT / ar["file_path"]
            assert sha256_file(fpath) == ar["sha256"], f"Hash mismatch for {fpath}"
            df_f = pd.read_csv(fpath)
            cc = "condition" if "condition" in df_f.columns else "condition_id"
            tc = "y_true_um" if "y_true_um" in df_f.columns else "y_true"
            pc = "y_pred_raw_um" if "y_pred_raw_um" in df_f.columns else "y_pred_raw"
            part = df_f[[cc, "source_row_id", tc, pc]].rename(columns={cc: "condition_id", tc: "y_true_um", pc: "y_pred_raw_um"})
            part["fold"] = int(ar["fold"])
            parts.append(part)
        all_p = pd.concat(parts, ignore_index=True)
        assert len(all_p) == 17 * 19098, f"Expected 324,666 rows for {pid}, got {len(all_p)}"
        assert not all_p.duplicated(subset=["condition_id", "source_row_id"]).any(), f"Duplicate key in {pid}"
        assert set(all_p["condition_id"].unique()) == set(CONDITIONS_17), f"Condition mismatch in {pid}"
        assert np.all(np.isfinite(all_p["y_pred_raw_um"].to_numpy())), f"Non-finite prediction in {pid}"
        exp_t = man_target.loc[all_p["source_row_id"].to_numpy()].to_numpy()
        assert np.allclose(all_p["y_true_um"].to_numpy(), exp_t, rtol=0.0, atol=1e-6), f"Target mismatch in {pid}"
        total_rows += len(all_p)

    assert total_rows == 2272662
    (e_dir / "M08C_PREDICTION_PAIRING_VERIFICATION.json").write_text(
        json.dumps({"verified": True, "pipelines": 7, "conditions": 17, "rows_per_pipeline": 324666, "total_verified_rows": total_rows, "duplicates": 0}, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame([
        {"endpoint_id": "C1a", "model_a": "E06", "model_b": "E01", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 1, "n_records": 19098},
        {"endpoint_id": "C1b", "model_a": "E06", "model_b": "E01", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 16, "n_records": 305568},
        {"endpoint_id": "C2", "model_a": "E06", "model_b": "E07", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 16, "n_records": 305568},
        {"endpoint_id": "C3", "model_a": "E05", "model_b": "E01", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 16, "n_records": 305568},
        {"endpoint_id": "C4", "model_a": "E10", "model_b": "E07", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 16, "n_records": 305568},
        {"endpoint_id": "C5", "model_a": "E09", "model_b": "E01", "population": "ZERO_WIDTH_4900", "n_obs": 4900, "n_conditions": 16, "n_records": 78400},
        {"endpoint_id": "C6", "model_a": "B09", "model_b": "E01", "population": "ALL_19098", "n_obs": 19098, "n_conditions": 1, "n_records": 19098},
    ]).to_csv(e_dir / "M08C_ENDPOINT_SUPPORT_REGISTER.csv", index=False)


def main() -> None:
    run_dir = create_run_dir()
    run_stages_ab(run_dir)
    run_stages_cd(run_dir)
    print(json.dumps({"run_dir": str(run_dir), "status": "STAGES_ABCD_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
