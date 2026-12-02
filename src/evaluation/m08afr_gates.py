"""M08A-FR Gates (G01–G16) and Independent Controller-Side G08 Verification."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd


def verify_g08_sg06(
    probe_summary_path: Path,
    probe_a_csv: Path,
    probe_b_csv: Path,
    hist_replay_csv: Path,
    hist_reference_csv: Path,
    *,
    tolerance_um: float = 1e-4,
    expected_artifact_sha256: str,
) -> Dict[str, Any]:
    """Independently verify SG06 Load A vs Load B synthetic repeatability and 1 historical replay."""
    checks: List[Dict[str, Any]] = []
    if not (probe_summary_path.is_file() and probe_a_csv.is_file() and probe_b_csv.is_file() and hist_replay_csv.is_file()):
        return {"gate": "G08", "model_id": "SG06", "passed": False, "reason": "Missing probe output files", "checks": checks}

    summary = json.loads(probe_summary_path.read_text(encoding="utf-8"))
    df_a = pd.read_csv(probe_a_csv, float_precision="round_trip")
    df_b = pd.read_csv(probe_b_csv, float_precision="round_trip")
    df_hr = pd.read_csv(hist_replay_csv, float_precision="round_trip")
    df_ref = pd.read_csv(hist_reference_csv, float_precision="round_trip")

    pred_a = df_a["y_pred"].to_numpy(dtype=np.float64)
    pred_b = df_b["y_pred"].to_numpy(dtype=np.float64)
    syn_max_diff = float(np.max(np.abs(pred_a - pred_b)))
    syn_finite = bool(np.all(np.isfinite(pred_a)) and np.all(np.isfinite(pred_b)))
    syn_len_ok = bool(len(pred_a) == 64 and len(pred_b) == 64)

    # Historical replay comparison against saved Run 23 predictions
    orig_col = next((c for c in ("y_probe_train", "y_pred_orig", "y_probe_reload", "y_pred") if c in df_ref.columns), None)
    if orig_col is None:
        return {"gate": "G08", "model_id": "SG06", "passed": False, "reason": f"Missing reference col in {hist_reference_csv}", "checks": checks}
    hr_pred = df_hr["y_pred"].to_numpy(dtype=np.float64)
    hr_orig = df_ref[orig_col].to_numpy(dtype=np.float64)
    hr_max_diff = float(np.max(np.abs(hr_pred - hr_orig))) if len(hr_pred) == len(hr_orig) else float("inf")

    checks.append({"check": "refits_count_zero", "passed": int(summary.get("refits_count", -1)) == 0, "value": summary.get("refits_count")})
    checks.append({"check": "historical_replays_one", "passed": int(summary.get("historical_replays", -1)) == 1, "value": summary.get("historical_replays")})
    checks.append({"check": "artifact_sha256_match", "passed": summary.get("artifact_sha256") == expected_artifact_sha256, "value": summary.get("artifact_sha256")})
    checks.append({"check": "synthetic_probe_finite_64", "passed": syn_finite and syn_len_ok, "value": len(pred_a)})
    checks.append({"check": "synthetic_load_a_vs_b_tol", "passed": syn_finite and syn_max_diff <= tolerance_um, "value": syn_max_diff, "tolerance": tolerance_um})
    checks.append({"check": "historical_replay_tol", "passed": np.isfinite(hr_max_diff) and hr_max_diff <= tolerance_um, "value": hr_max_diff, "tolerance": tolerance_um})

    passed = all(c["passed"] for c in checks)
    return {
        "gate": "G08",
        "model_id": "SG06",
        "passed": passed,
        "synthetic_max_abs_diff_um": syn_max_diff,
        "historical_replay_max_abs_diff_um": hr_max_diff,
        "tolerance_um": tolerance_um,
        "checks": checks,
    }


def verify_g08_fm03(
    probe_summary_path: Path,
    ctx_a_csv: Path,
    ctx_b_csv: Path,
    *,
    tolerance_um: float = 0.10,
    expected_ckpt_sha256: str,
) -> Dict[str, Any]:
    """Independently verify FM03 Context A vs Context B repeatability and strict config."""
    checks: List[Dict[str, Any]] = []
    if not (probe_summary_path.is_file() and ctx_a_csv.is_file() and ctx_b_csv.is_file()):
        return {"gate": "G08", "model_id": "FM03", "passed": False, "reason": "Missing FM03 probe files", "checks": checks}

    summary = json.loads(probe_summary_path.read_text(encoding="utf-8"))
    df_a = pd.read_csv(ctx_a_csv, float_precision="round_trip")
    df_b = pd.read_csv(ctx_b_csv, float_precision="round_trip")

    pred_a = df_a["y_pred"].to_numpy(dtype=np.float64)
    pred_b = df_b["y_pred"].to_numpy(dtype=np.float64)
    max_diff = float(np.max(np.abs(pred_a - pred_b)))
    finite_ok = bool(np.all(np.isfinite(pred_a)) and np.all(np.isfinite(pred_b)) and len(pred_a) == 64 and len(pred_b) == 64)

    cfg = summary.get("config", {})
    checks.append({"check": "context_constructions_le_2", "passed": 1 <= int(summary.get("context_constructions", 0)) <= 2, "value": summary.get("context_constructions")})
    checks.append({"check": "context_b_live", "passed": bool(summary.get("context_b_kept_alive", False)), "value": summary.get("context_b_kept_alive")})
    checks.append({"check": "checkpoint_sha256_match", "passed": summary.get("checkpoint_sha256") == expected_ckpt_sha256, "value": summary.get("checkpoint_sha256")})
    checks.append({"check": "use_amp_auto", "passed": cfg.get("use_amp") == "auto", "value": cfg.get("use_amp")})
    checks.append({"check": "offload_mode_cpu", "passed": cfg.get("offload_mode") == "cpu", "value": cfg.get("offload_mode")})
    checks.append({"check": "batch_size_1", "passed": int(cfg.get("batch_size", 0)) == 1, "value": cfg.get("batch_size")})
    checks.append({"check": "n_estimators_16", "passed": int(cfg.get("n_estimators", 0)) == 16, "value": cfg.get("n_estimators")})
    checks.append({"check": "use_fa3_false", "passed": cfg.get("use_fa3") is False, "value": cfg.get("use_fa3")})
    checks.append({"check": "random_state_42", "passed": int(cfg.get("random_state", -1)) == 42, "value": cfg.get("random_state")})
    checks.append({"check": "allow_auto_download_false", "passed": cfg.get("allow_auto_download") is False, "value": cfg.get("allow_auto_download")})
    checks.append({"check": "device_cuda", "passed": str(summary.get("device", "")).startswith("cuda"), "value": summary.get("device")})
    checks.append({"check": "synthetic_probe_finite_64", "passed": finite_ok, "value": len(pred_a)})
    checks.append({"check": "context_a_vs_b_tol", "passed": finite_ok and max_diff <= tolerance_um, "value": max_diff, "tolerance": tolerance_um})

    passed = all(c["passed"] for c in checks)
    return {
        "gate": "G08",
        "model_id": "FM03",
        "passed": passed,
        "context_max_abs_diff_um": max_diff,
        "tolerance_um": tolerance_um,
        "checks": checks,
    }


def verify_staged_predictions(
    staged_csv_gz: Path,
    *,
    expected_rows: int,
    expected_conditions: int = 17,
) -> Dict[str, Any]:
    """Verify G09–G11: staged predictions exist, have exact row & condition counts, and are finite."""
    if not staged_csv_gz.is_file():
        return {"gate": "G09_G11", "passed": False, "reason": f"Missing {staged_csv_gz}"}
    df = pd.read_csv(staged_csv_gz, float_precision="round_trip")
    n_rows = int(len(df))
    n_conds = int(df["condition"].nunique()) if "condition" in df.columns else 0
    y_pred = df["y_pred"].to_numpy(dtype=np.float64) if "y_pred" in df.columns else np.array([])
    finite_ok = bool(len(y_pred) == expected_rows and np.all(np.isfinite(y_pred)))
    passed = bool(n_rows == expected_rows and n_conds == expected_conditions and finite_ok)
    return {
        "gate": "G09_G11",
        "passed": passed,
        "n_rows": n_rows,
        "expected_rows": expected_rows,
        "n_conditions": n_conds,
        "expected_conditions": expected_conditions,
        "all_finite": finite_ok,
    }
