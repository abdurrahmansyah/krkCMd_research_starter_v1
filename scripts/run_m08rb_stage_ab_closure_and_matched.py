"""Run 32 (M08R-B) Stages A & B:
Run directory initialization, Run 31 formal acceptance, protected/env baselines,
and exact 22-definition corrected matched-reference analysis.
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


def lins_ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    yt, yp = np.asarray(y_true, dtype=np.float64), np.asarray(y_pred, dtype=np.float64)
    mt, mp = yt.mean(), yp.mean()
    vt, vp = yt.var(ddof=0), yp.var(ddof=0)
    cov = np.mean((yt - mt) * (yp - mp))
    denom = vt + vp + (mt - mp) ** 2
    return float((2.0 * cov) / denom) if denom > 0 else 0.0


def create_run_dir() -> Path:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_dir = REPO_ROOT / "reports" / "runs" / f"M08RB_{ts}_{host}"
    for sub in [
        "governance", "historical_closure", "corrected_matched_analysis", "source_snapshots",
        "data_identity", "aed_v2", "rf05_procedure", "controller", "tests", "synthetic_readiness",
        "persistent_ledgers", "scientific_attempts", "accepted_predictions", "rejected_evidence",
        "fitted_artifacts", "numerical_probes", "resource_evidence", "analysis",
        "statistical_planning", "figures", "notebook", "handoff",
    ]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "reports" / "runs" / "LATEST_M08RB_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    return run_dir


def write_stage_a(run_dir: Path) -> None:
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "resource_evidence" / "M08RB_ENVIRONMENT_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_dir.name, "phase": "before", "environments": env_before}, indent=2),
        encoding="utf-8",
    )

    protected = [
        REPO_ROOT / "AGENT.md",
        REPO_ROOT / "configs" / "model_registry.yaml",
        RAW_CSV,
        REPO_ROOT / "data" / "raw" / "krkCMd_scripts.zip",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "Crack_Multi_Intersection_ROI_ImagJ.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat",
        REPO_ROOT / "src" / "reference" / "aed_original_port_v1.py",
        REPO_ROOT / "src" / "reference" / "dlm_original_compat_v1.py",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv",
        REPO_ROOT / "reports" / "runs" / "M08RA_20261204_081555_DESKTOP-CQB09OU" / "persistent_ledger" / "m08ra_synthetic_budget.sqlite",
    ]
    pd.DataFrame([
        {"path": str(p), "exists": p.exists(), "size_bytes": p.stat().st_size if p.exists() else None, "sha256": sha256_file(p) if p.exists() else None}
        for p in protected
    ]).to_csv(run_dir / "historical_closure" / "M08RB_PROTECTED_FILE_REGISTER.csv", index=False)

    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    idx = dec_txt.find("## D-030A")
    (run_dir / "governance" / "M08RB_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M08R-B Exact Researcher Authorization (D-030A–D-030L)\n\n"
        "Status: `APPROVED BY RESEARCHER`\n\n"
        + (dec_txt[idx:].strip() if idx != -1 else "")
        + "\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08RB_RUN31_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# M08R-B Run 31 Researcher Acceptance Addendum\n\n"
        "- **Run 31 ID:** `M08RA_20261204_081555_DESKTOP-CQB09OU`\n"
        "- **Researcher Disposition (`D-030B`):** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Evidence (`D-030A`):** `19,098` original observations, `38,196` stored reference values (`57,294` total verified values), `5` verified ZIP archives (`159` entries, `154` verified internal checksums), `2` finalized synthetic jobs (`RR01`, `RR05`), `3` blocked jobs (`RR02–RR04`), `4.171 s` synthetic time, `8` RF05 paired synthetic predictions with `0.0 µm` discrepancy.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08RB_RUN31_LIMITATIONS_ERRATUM.md").write_text(
        "# M08R-B Run 31 Limitations Erratum\n\n"
        "1. Original AED native VBA parity remains unverified.\n"
        "2. AED Port V1 contains identified semantic differences (addressed in V2).\n"
        "3. Actual dataset Stage labels are `1–6` (internal `0–5` requires explicit mapping).\n"
        "4. Original DLM MATLAB runtime unavailable (`BLOCKED_MATLAB_RUNTIME`).\n"
        "5. `krknet.mat` inspection was metadata/MCOS-token only.\n"
        "6. Exact original DLM training membership unresolved (`EXACT_TRAINING_MEMBERSHIP_UNVERIFIED`).\n"
        "7. Exact stored `DLMwidth`-to-`krknet.mat` linkage unresolved (`STORED_OUTPUT_ARTIFACT_LINKAGE_UNRESOLVED`).\n"
        "8. Stored `DLMwidth` is method-native clipped output (not verified unclipped neural output).\n"
        "9. `RF05` synthetic readiness does not prove 50-epoch training stability.\n"
        "10. Run 31 matched-reference roster contained unauthorized definitions and omitted `RF01`/`RF02`/`E11` (corrected in Run 32 Stage B).\n"
        "11. Notebook 18 relied partly on precomputed summaries.\n",
        encoding="utf-8",
    )


def _compute_clean_row(method: str, perm_id: str, cat: str, proto: str, prov: str, yt: np.ndarray, yp: np.ndarray, aed_m: float, dlm_m: float) -> dict[str, Any]:
    diff = yp - yt
    ae = np.abs(diff)
    zw = yt == 0
    pw = yt > 0
    return {
        "method": method,
        "permanent_model_id": perm_id,
        "evidence_category": cat,
        "protocol": proto,
        "provenance": prov,
        "matched_n": int(len(yt)),
        "raw_clean_mae_um": float(ae.mean()),
        "raw_clean_rmse_um": float(np.sqrt(np.mean(diff ** 2))),
        "ccc": lins_ccc(yt, yp),
        "mean_signed_error_um": float(diff.mean()),
        "tol_5um": float((ae <= 5.0).mean()),
        "tol_10um": float((ae <= 10.0).mean()),
        "tol_20um": float((ae <= 20.0).mean()),
        "tol_50um": float((ae <= 50.0).mean()),
        "zero_width_mae_um": float(ae[zw].mean()) if np.any(zw) else float("nan"),
        "positive_width_mae_um": float(ae[pw].mean()) if np.any(pw) else float("nan"),
        "obs_diff_vs_aed_mae_um": float(ae.mean() - aed_m),
        "obs_diff_vs_dlm_mae_um": float(ae.mean() - dlm_m),
        "comparison_label": "HISTORICAL_REFERENCE_BASELINE" if cat.startswith("Category_A") or cat.startswith("Category_B") else "OBSERVED_DESCRIPTIVE_DIFFERENCE",
    }


def write_stage_b(run_dir: Path) -> None:
    cdir = run_dir / "corrected_matched_analysis"
    raw_df = pd.read_csv(RAW_CSV)
    obs = pd.DataFrame({
        "source_row_id": np.arange(len(raw_df), dtype=np.int64),
        "MANwidth_um": raw_df["MANwidth"].astype(np.float64),
        "AEDwidth_raw_um": raw_df["AEDwidth"].astype(np.float64),
        "DLMwidth_raw_um": raw_df["DLMwidth"].astype(np.float64),
    }).set_index("source_row_id")

    # Authoritative 22 approved definitions from M08AFR integrated leaderboards
    t1 = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08AFR_20261202_150110_DESKTOP-CQB09OU" / "analysis" / "M08AFR_INTEGRATED_TRACK_I_LEADERBOARD.csv")
    t2 = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08AFR_20261202_150110_DESKTOP-CQB09OU" / "analysis" / "M08AFR_INTEGRATED_TRACK_II_LEADERBOARD.csv")
    approved_df = pd.concat([t1[["pipeline_id", "approved_role"]], t2[["pipeline_id", "approved_role"]]], ignore_index=True).drop_duplicates(subset=["pipeline_id"]).reset_index(drop=True)
    assert len(approved_df) == 22, f"Expected 22 unique approved definitions, got {len(approved_df)}"
    approved_df.to_csv(cdir / "M08RB_APPROVED_AI_DEFINITION_REGISTER.csv", index=False)

    pd.DataFrame([
        {"excluded_pipeline_id": "DL03__RP05__AU00", "reason": "Unauthorized substitute in Run 31 matched table"},
        {"excluded_pipeline_id": "DL03__RP05__AU04", "reason": "Unauthorized substitute in Run 31 matched table"},
        {"excluded_pipeline_id": "ML01__RP02__AU00", "reason": "Unauthorized substitute in Run 31 matched table"},
        {"excluded_pipeline_id": "HY03_DUAL_CONCAT__RP05__AU04_UM01", "reason": "Unauthorized gated 50-epoch substitute"},
        {"excluded_pipeline_id": "HY03_SINGLE_RAW__RP00__AU04", "reason": "Unauthorized HY03 Single 100-epoch definition"},
    ]).to_csv(cdir / "M08RB_UNAUTHORIZED_EVIDENCE_EXCLUSION_REGISTER.csv", index=False)

    pd.DataFrame([
        {"canonical_permanent_id": "HY03", "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "role_id": "E06", "note": "Single raw, fixed 50 epochs"},
        {"canonical_permanent_id": "HY03", "pipeline_id": "HY03_DUAL_CONCAT__RP05__AU04", "role_id": "E11", "note": "HY03-V06 dual gated, fixed 100 epochs (DEFINITION_MATCH_PROCEDURE_UNRESOLVED)"},
        {"canonical_permanent_id": "ML01", "pipeline_id": "ML01__RP00__AU00", "role_id": "B01 / E01", "note": "Track I & Track II alias deduplicated"},
        {"canonical_permanent_id": "ML05", "pipeline_id": "ML05__RP00__AU00", "role_id": "B04 / E02", "note": "Track I & Track II alias deduplicated"},
    ]).to_csv(cdir / "M08RB_HISTORICAL_IDENTITY_MAPPING.csv", index=False)

    # Build immutable source allowlist for Protocol B 22 definitions
    m08a_dir = REPO_ROOT / "reports" / "runs" / "M08A_20261201_232116_DESKTOP-CQB09OU" / "predictions"
    m08ac_dir = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "attempts"
    m08afr_dir = REPO_ROOT / "reports" / "runs" / "M08AFR_20261202_150110_DESKTOP-CQB09OU" / "execution"

    allow_rows = []
    clean_parts = []
    for pid in approved_df["pipeline_id"]:
        if pid == "FM03__RP00__AU00":
            files = sorted((m08afr_dir / f"FM03-F{f}-FB" / "attempt_001" / "staged_scored_predictions.csv.gz") for f in range(3))
            src_run = "M08AFR_20261202_150110_DESKTOP-CQB09OU"
            cond_col, true_col, pred_col = "condition", "y_true_um", "y_pred_raw_um"
            prov = "RUN27_RECOVERY_VERIFIED_AND_ACCEPTED"
        elif pid in {"DL03__RP05__AU03", "ML01__RP02__AU04", "ML01__RP05__AU01", "ML01__RP05__AU02", "ML01__RP05__AU03"}:
            files = sorted((m08ac_dir / pid / f"fold_{f}" / "attempt_001" / "staged_scored_predictions.csv.gz") for f in range(3))
            src_run = "M08AC_20261202_114234_DESKTOP-CQB09OU"
            cond_col, true_col, pred_col = "condition_id", "y_true_um", "y_pred_raw_um"
            prov = "NEW_PROCEDURE_VERIFIED_AND_ACCEPTED"
        elif pid == "SG06__RP00__AU00":
            files = [
                m08afr_dir / "SG06-F0-SA" / "attempt_001" / "staged_scored_predictions.csv.gz",
                m08a_dir / "SG06__RP00__AU00__fold_1.csv.gz",
                m08a_dir / "SG06__RP00__AU00__fold_2.csv.gz",
            ]
            src_run = "M08A+M08AFR"
            cond_col, true_col, pred_col = None, None, None
            prov = "RUN27_RECOVERY_VERIFIED_AND_ACCEPTED"
        else:
            files = sorted((m08a_dir / f"{pid}__fold_{f}.csv.gz") for f in range(3))
            src_run = "M08A_20261201_232116_DESKTOP-CQB09OU"
            cond_col, true_col, pred_col = "condition_id", "y_true", "y_pred_raw"
            prov = "MATCHING_PROCEDURE_VERIFIED"

        pid_chunks = []
        for fold_idx, fpath in enumerate(files):
            assert fpath.exists(), f"Missing allowlisted file: {fpath}"
            allow_rows.append({
                "pipeline_id": pid,
                "fold": fold_idx,
                "run_id": src_run,
                "provenance": prov,
                "file_path": str(fpath.relative_to(REPO_ROOT)),
                "sha256": sha256_file(fpath),
            })
            df_f = pd.read_csv(fpath)
            cc = "condition" if "condition" in df_f.columns else "condition_id"
            tc = "y_true_um" if "y_true_um" in df_f.columns else "y_true"
            pc = "y_pred_raw_um" if "y_pred_raw_um" in df_f.columns else "y_pred_raw"
            c_df = df_f[df_f[cc] == "CLEAN"][["source_row_id", tc, pc]].rename(columns={tc: "y_true_um", pc: "y_pred_raw_um"})
            c_df["pipeline_id"] = pid
            pid_chunks.append(c_df)

        pid_all = pd.concat(pid_chunks, ignore_index=True)
        # Strict duplicate rejection (NO drop_duplicates!)
        if pid_all["source_row_id"].duplicated().any():
            raise ValueError(f"Duplicate source_row_id detected in {pid}")
        if len(pid_all) != 19098:
            raise ValueError(f"Expected 19098 CLEAN rows for {pid}, got {len(pid_all)}")
        pid_all = pid_all.sort_values("source_row_id")
        yt_exp = obs.loc[pid_all["source_row_id"].to_numpy(), "MANwidth_um"].to_numpy()
        if not np.allclose(pid_all["y_true_um"].to_numpy(), yt_exp, rtol=0.0, atol=1e-6):
            raise ValueError(f"MANwidth target mismatch for {pid}")
        clean_parts.append((pid, prov, pid_all))

    pd.DataFrame(allow_rows).to_csv(cdir / "M08RB_ACCEPTED_PREDICTION_SOURCE_ALLOWLIST.csv", index=False)

    # Build Protocol B corrected table
    yt_full = obs["MANwidth_um"].to_numpy()
    aed_full = obs["AEDwidth_raw_um"].to_numpy()
    dlm_full = obs["DLMwidth_raw_um"].to_numpy()
    aed_mae_full = float(np.abs(aed_full - yt_full).mean())
    dlm_mae_full = float(np.abs(dlm_full - yt_full).mean())

    pb_rows = [
        _compute_clean_row("RF03_STORED_AEDWIDTH", "RF03", "Category_A_Historical_Stored_AEDwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE", yt_full, aed_full, aed_mae_full, dlm_mae_full),
        _compute_clean_row("RF04_STORED_DLMWIDTH", "RF04", "Category_B_Historical_Stored_DLMwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE_OVERLAP_UNRESOLVED", yt_full, dlm_full, aed_mae_full, dlm_mae_full),
    ]
    for pid, prov, pid_all in clean_parts:
        perm = "HY03" if pid.startswith("HY03") else pid.split("__")[0]
        pb_rows.append(_compute_clean_row(pid, perm, "Category_F_Accepted_Primary_3Fold_AI", "Protocol_B_3Fold", prov, pid_all["y_true_um"].to_numpy(), pid_all["y_pred_raw_um"].to_numpy(), aed_mae_full, dlm_mae_full))
    pd.DataFrame(pb_rows).sort_values("raw_clean_mae_um").to_csv(cdir / "M08RB_CORRECTED_PROTOCOL_B_CLEAN_COMPARISON.csv", index=False)

    # Five-fold complete (10) & partial FM03 separate common-support
    b1_dir = REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU" / "predictions"
    b1_by_pid: dict[str, list[pd.DataFrame]] = {}
    for f in sorted(b1_dir.glob("*.csv.gz")):
        d = pd.read_csv(f)
        c = d[d["condition_id"] == "CLEAN"][["pipeline_id", "source_row_id", "y_true_um", "y_pred_raw_um"]]
        b1_by_pid.setdefault(str(c["pipeline_id"].iloc[0]), []).append(c)

    f5_comp_rows = [
        _compute_clean_row("RF03_STORED_AEDWIDTH", "RF03", "Category_A_Historical_Stored_AEDwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE", yt_full, aed_full, aed_mae_full, dlm_mae_full),
        _compute_clean_row("RF04_STORED_DLMWIDTH", "RF04", "Category_B_Historical_Stored_DLMwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE", yt_full, dlm_full, aed_mae_full, dlm_mae_full),
    ]
    f5_part_rows = []
    for pid, chunks in sorted(b1_by_pid.items()):
        df_p = pd.concat(chunks, ignore_index=True).sort_values("source_row_id")
        if df_p["source_row_id"].duplicated().any():
            raise ValueError(f"Duplicate in 5-fold {pid}")
        sids = df_p["source_row_id"].to_numpy()
        yt_s = obs.loc[sids, "MANwidth_um"].to_numpy()
        if not np.allclose(df_p["y_true_um"].to_numpy(), yt_s, rtol=0.0, atol=1e-6):
            raise ValueError(f"MANwidth mismatch in 5-fold {pid}")
        aed_s = float(np.abs(obs.loc[sids, "AEDwidth_raw_um"].to_numpy() - yt_s).mean())
        dlm_s = float(np.abs(obs.loc[sids, "DLMwidth_raw_um"].to_numpy() - yt_s).mean())
        if len(df_p) == 19098:
            f5_comp_rows.append(_compute_clean_row(pid, pid.split("__")[0], "Category_G_Closed_5Fold_Complete_AI", "Protocol_B5_5Fold", "COMPLETE_5FOLD_19098", yt_s, df_p["y_pred_raw_um"].to_numpy(), aed_s, dlm_s))
        else:
            f5_part_rows.append(_compute_clean_row("RF03_STORED_AEDWIDTH_COMMON_SUPPORT", "RF03", "Category_A_Common_Support", "Protocol_B5_Partial_Support", f"COMMON_SUPPORT_{len(df_p)}", yt_s, obs.loc[sids, "AEDwidth_raw_um"].to_numpy(), aed_s, dlm_s))
            f5_part_rows.append(_compute_clean_row("RF04_STORED_DLMWIDTH_COMMON_SUPPORT", "RF04", "Category_B_Common_Support", "Protocol_B5_Partial_Support", f"COMMON_SUPPORT_{len(df_p)}", yt_s, obs.loc[sids, "DLMwidth_raw_um"].to_numpy(), aed_s, dlm_s))
            f5_part_rows.append(_compute_clean_row(pid, pid.split("__")[0], "Category_G_Partial_5Fold_FM03", "Protocol_B5_Partial_Support", f"PARTIAL_4_OF_5_FOLDS_{len(df_p)}", yt_s, df_p["y_pred_raw_um"].to_numpy(), aed_s, dlm_s))

    pd.DataFrame(f5_comp_rows).sort_values("raw_clean_mae_um").to_csv(cdir / "M08RB_CORRECTED_FIVE_FOLD_COMPLETE_COMPARISON.csv", index=False)
    pd.DataFrame(f5_part_rows).sort_values("raw_clean_mae_um").to_csv(cdir / "M08RB_CORRECTED_FIVE_FOLD_FM03_COMMON_SUPPORT.csv", index=False)

    # LOSO (8 complete)
    b2_dir = REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "predictions"
    b2_by_pid: dict[str, list[pd.DataFrame]] = {}
    for f in sorted(b2_dir.glob("*.csv.gz")):
        d = pd.read_csv(f)
        c = d[d["condition_id"] == "CLEAN"][["pipeline_id", "source_row_id", "y_true_um", "y_pred_raw_um"]]
        b2_by_pid.setdefault(str(c["pipeline_id"].iloc[0]), []).append(c)
    loso_rows = [
        _compute_clean_row("RF03_STORED_AEDWIDTH", "RF03", "Category_A_Historical_Stored_AEDwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE", yt_full, aed_full, aed_mae_full, dlm_mae_full),
        _compute_clean_row("RF04_STORED_DLMWIDTH", "RF04", "Category_B_Historical_Stored_DLMwidth", "Stored_Original", "HISTORICAL_STORED_REFERENCE", yt_full, dlm_full, aed_mae_full, dlm_mae_full),
    ]
    for pid, chunks in sorted(b2_by_pid.items()):
        df_p = pd.concat(chunks, ignore_index=True).sort_values("source_row_id")
        assert not df_p["source_row_id"].duplicated().any() and len(df_p) == 19098
        perm = "HY03" if pid.startswith("HY03") else pid.split("__")[0]
        loso_rows.append(_compute_clean_row(pid, perm, "Category_H_Accepted_LOSO_AI", "Protocol_C_LOSO", "COMPLETE_LOSO_19098", df_p["y_true_um"].to_numpy(), df_p["y_pred_raw_um"].to_numpy(), aed_mae_full, dlm_mae_full))
    pd.DataFrame(loso_rows).sort_values("raw_clean_mae_um").to_csv(cdir / "M08RB_CORRECTED_LOSO_CLEAN_COMPARISON.csv", index=False)

    (cdir / "M08RB_MATCHED_REFERENCE_CORRECTION_ERRATUM.md").write_text(
        "# M08R-B Matched-Reference Correction Erratum (D-030C)\n\n"
        "- Corrected primary Protocol B matched table from Run 31's erroneous 23-AI roster to exact **22 approved unique AI definitions** (`420,156` CLEAN AI rows + `38,196` stored reference rows).\n"
        "- Excluded unauthorized historical substitutes (`DL03__RP05__AU00`, `DL03__RP05__AU04`, `ML01__RP02__AU00`, `HY03_DUAL_CONCAT__RP05__AU04_UM01`, `HY03_SINGLE_RAW__RP00__AU04`).\n"
        "- Restored missing `RF01__RP00__AU00` (`B12`), `RF02__RP00__AU00` (`B13`), and `HY03_DUAL_CONCAT__RP05__AU04` (`E11`).\n"
        "- Separated 5-fold `FM03` partial (`4/5` folds, `15,264` common support) from 10 complete 5-fold AI pipelines.\n",
        encoding="utf-8",
    )

    ver = {
        "protocol_b_ai_count": len(clean_parts),
        "protocol_b_ai_clean_rows": len(clean_parts) * 19098,
        "five_fold_complete_count": len(f5_comp_rows) - 2,
        "five_fold_fm03_common_support_rows": int(f5_part_rows[0]["matched_n"]) if f5_part_rows else 0,
        "loso_ai_count": len(loso_rows) - 2,
        "duplicates_detected": 0,
        "all_verified": True,
    }
    (cdir / "M08RB_MATCHED_REFERENCE_VERIFICATION.json").write_text(json.dumps(ver, indent=2), encoding="utf-8")
    print(json.dumps(ver, indent=2))


def main() -> None:
    run_dir = create_run_dir()
    write_stage_a(run_dir)
    write_stage_b(run_dir)
    print(json.dumps({"run_dir": str(run_dir), "status": "STAGES_A_B_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
