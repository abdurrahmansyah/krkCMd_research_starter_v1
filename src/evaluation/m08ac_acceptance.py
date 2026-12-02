"""Evidence-driven G01-G15 pre-commit & G16 post-commit acceptance verification for M08A-C (D-023D, D-023E)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08a_acceptance import REQUIRED_17_CONDITIONS


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_json(path: Optional[Path]) -> Optional[Dict[str, Any]]:
    if path is None or not Path(path).is_file():
        return None
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None


def map_runner_resource_fields(res: Dict[str, Any], stage: str) -> Dict[str, Any]:
    """Fail-closed resource mapping using peak_vram_delta_mib (missing optional VRAM stays None, never 0)."""
    required = ["returncode", "timed_out", "suspend_detected", "violation_reason", "elapsed_sec"]
    for req in required:
        if req not in res:
            raise KeyError(f"Missing required runner field '{req}' in stage '{stage}'")
    vram_delta = res.get("peak_vram_delta_mib", res.get("peak_gpu_used_mb"))
    return {
        "stage": stage,
        "returncode": res["returncode"],
        "timed_out": res["timed_out"],
        "suspend_detected": res["suspend_detected"],
        "violation_reason": res["violation_reason"],
        "elapsed_sec": float(res["elapsed_sec"]),
        "peak_rss_bytes": res.get("peak_rss_bytes"),
        "peak_vram_delta_mib": float(vram_delta) if vram_delta is not None else None,
    }


def evaluate_g01_to_g15_precommit(
    *,
    allowlist: Dict[str, Any],
    pipeline_id: str,
    fold_id: int,
    attempt_id: str,
    attempt_dir: Path,
    ledger_slot: Optional[Dict[str, Any]],
    train_worker_json: Optional[Path],
    train_runner_json: Optional[Path],
    inf_worker_json: Optional[Path],
    inf_runner_json: Optional[Path],
    score_worker_json: Optional[Path],
    artifact_path: Optional[Path],
    reload_probe_csv: Optional[Path],
    expected_probe_sha256: str,
    expected_probe_n_rows: int,
    reload_tolerance_um: float,
    scored_predictions_csv: Optional[Path],
    eval_matrix_register_df: pd.DataFrame,
    expected_fit_pop_hash: str,
    expected_fit_y_hash: str,
    expected_fit_rows: int,
    expected_val_ids_sha256: str,
    expected_y_val_sha256: str,
    expected_val_rows: int,
) -> Dict[str, Any]:
    gates: List[Dict[str, Any]] = []

    def add(gid: str, ok: bool, reason: str = "") -> None:
        gates.append({"gate_id": gid, "passed": bool(ok), "reason": "OK" if ok else reason})

    pspec = allowlist.get("pipelines", {}).get(pipeline_id)
    # G01 Authorization against immutable researcher allowlist
    g01_ok = pspec is not None and fold_id in pspec.get("folds", [])
    add("G01_AUTHORIZATION", g01_ok, "Pipeline or fold not in immutable D-023G allowlist")

    # G02 Attempt identity & exclusive dir
    g02_ok = (
        attempt_id == "attempt_001"
        and ledger_slot is not None
        and ledger_slot.get("attempt_id") == "attempt_001"
        and ledger_slot.get("pipeline_id") == pipeline_id
        and ledger_slot.get("fold_id") == int(fold_id)
        and ledger_slot.get("attempt_dir") == str(attempt_dir)
        and ledger_slot.get("state") == "SCORED"
        and int(ledger_slot.get("accepted", 1)) == 0
    )
    add("G02_ATTEMPT_IDENTITY", g02_ok, "Attempt identity, exclusive dir, or SCORED ledger state mismatch")

    # G03 Worker completion
    tw = _load_json(train_worker_json)
    iw = _load_json(inf_worker_json)
    sw = _load_json(score_worker_json)
    g03_ok = (
        tw is not None and iw is not None and sw is not None
        and tw.get("status") == "COMPLETE"
        and iw.get("status") == "COMPLETE"
        and sw.get("status") == "COMPLETE"
    )
    add("G03_WORKER_EVIDENCE", g03_ok, "Missing or incomplete train/inf/score worker record")

    # G04 & G05 Runner & Watchdog (strictly fail-closed on missing required fields)
    tr = _load_json(train_runner_json)
    ir = _load_json(inf_runner_json)
    g04_ok = (
        tr is not None and ir is not None
        and tr.get("returncode") == 0 and ir.get("returncode") == 0
        and tr.get("elapsed_sec") is not None and ir.get("elapsed_sec") is not None
    )
    add("G04_RUNNER_EVIDENCE", g04_ok, "Missing runner record, missing fields, or nonzero returncode")

    g05_ok = (
        tr is not None and ir is not None
        and tr.get("timed_out") is False and ir.get("timed_out") is False
        and tr.get("suspend_detected") is False and ir.get("suspend_detected") is False
        and "violation_reason" in tr and tr.get("violation_reason") is None
        and "violation_reason" in ir and ir.get("violation_reason") is None
    )
    add("G05_WATCHDOG_EVIDENCE", g05_ok, "Missing watchdog fields, timeout, suspend, or resource violation")

    # G06 Fitted artifact
    art_exists = artifact_path is not None and Path(artifact_path).is_file() and Path(artifact_path).stat().st_size > 0
    art_sha = sha256_file(Path(artifact_path)) if art_exists else None
    g06_ok = (
        art_exists and tw is not None and iw is not None
        and art_sha == tw.get("artifact_sha256")
        and art_sha == iw.get("artifact_sha256")
        and tw.get("artifact_has_fitted_state") is True
    )
    add("G06_FITTED_ARTIFACT", g06_ok, "Missing artifact, SHA mismatch, or no fitted state")

    # G07 Scientific identity (target & membership hashes bound!)
    exp_epochs = pspec.get("epochs") if pspec else None
    exp_backend = pspec.get("backend") if pspec else None
    actual_dev = str(tw.get("device", "")) if tw else ""
    cpu_fallback = bool(exp_backend == "cuda:0" and not actual_dev.startswith("cuda"))
    g07_ok = (
        tw is not None and pspec is not None
        and tw.get("config_sha256") == pspec.get("config_sha256")
        and tw.get("fit_pop_hash") == expected_fit_pop_hash
        and tw.get("fit_y_hash") == expected_fit_y_hash
        and int(tw.get("n_fit_rows", -1)) == int(expected_fit_rows)
        and tw.get("heldout_contamination") is False
        and (exp_epochs is None or tw.get("actual_epochs") == exp_epochs)
        and not cpu_fallback
    )
    add("G07_SCIENTIFIC_IDENTITY", g07_ok, "Config, fit profile/target hash, epochs, contamination, or backend mismatch")

    # G08 Independent reload parity recomputation from saved synthetic probe CSV
    g08_ok = False
    if reload_probe_csv is not None and Path(reload_probe_csv).is_file() and tw is not None and iw is not None:
        try:
            pdf = pd.read_csv(reload_probe_csv, float_precision="round_trip")
            if (
                len(pdf) == expected_probe_n_rows
                and "probe_row_id" in pdf.columns
                and np.array_equal(pdf["probe_row_id"].to_numpy(dtype=np.int64), np.arange(expected_probe_n_rows, dtype=np.int64))
                and np.isfinite(pdf["y_probe_orig"].to_numpy(dtype=np.float64)).all()
                and np.isfinite(pdf["y_probe_reload"].to_numpy(dtype=np.float64)).all()
                and iw.get("probe_sha256") == expected_probe_sha256
                and iw.get("artifact_sha256") == art_sha
            ):
                recomp_diff = np.abs(pdf["y_probe_orig"].to_numpy(dtype=np.float64) - pdf["y_probe_reload"].to_numpy(dtype=np.float64))
                max_diff = float(recomp_diff.max())
                g08_ok = max_diff <= float(reload_tolerance_um)
        except Exception:
            g08_ok = False
    add("G08_RELOAD_PARITY", g08_ok, "Synthetic reload probe invalid, key/hash mismatch, or diff > tolerance")

    # Load scored predictions for G09-G15
    pred_df = None
    if scored_predictions_csv is not None and Path(scored_predictions_csv).is_file():
        try:
            pred_df = pd.read_csv(scored_predictions_csv, float_precision="round_trip")
        except Exception:
            pred_df = None

    # G09 Prediction keys
    exp_rows = 17 * int(expected_val_rows)
    g09_ok = False
    if pred_df is not None and len(pred_df) == exp_rows:
        dup = int(pred_df.duplicated(subset=["pipeline_id", "fold_id", "condition_id", "source_row_id"]).sum())
        g09_ok = (dup == 0) and (set(pred_df["pipeline_id"].astype(str)) == {pipeline_id}) and (set(pred_df["fold_id"].astype(int)) == {int(fold_id)})
    add("G09_PREDICTION_KEYS", g09_ok, "Missing scored predictions, wrong count, or duplicate/wrong canonical keys")

    g10_ok = False
    g11_ok = False
    g12_ok = False
    g13_ok = False
    g14_ok = False
    g15_ok = False

    if pred_df is not None and len(pred_df) > 0:
        conds = set(pred_df["condition_id"].astype(str).unique())
        g12_ok = conds == REQUIRED_17_CONDITIONS
        if {"y_pred_raw_um", "y_pred_nonnegative_um"}.issubset(pred_df.columns):
            raw_v = pred_df["y_pred_raw_um"].to_numpy(dtype=np.float64)
            nn_v = pred_df["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            g13_ok = bool(np.isfinite(raw_v).all())
            g15_ok = bool(np.isfinite(nn_v).all() and np.array_equal(nn_v, np.maximum(0.0, raw_v)))
        if g12_ok and "units" in pred_df.columns and set(pred_df["units"].astype(str)) == {"um"}:
            id_ok = True
            y_ok = True
            for cid in REQUIRED_17_CONDITIONS:
                sub = pred_df.loc[pred_df["condition_id"] == cid]
                if len(sub) != expected_val_rows:
                    id_ok = False
                    break
                if array_sha256(np.ascontiguousarray(sub["source_row_id"].to_numpy(dtype=np.int64))) != expected_val_ids_sha256:
                    id_ok = False
                    break
                if array_sha256(np.ascontiguousarray(sub["y_true_um"].to_numpy(dtype=np.float64))) != expected_y_val_sha256:
                    y_ok = False
                    break
            g10_ok = id_ok
            g14_ok = y_ok

        fold_reg = eval_matrix_register_df.loc[eval_matrix_register_df["fold"] == int(fold_id)]
        exp_hashes = dict(zip(fold_reg["condition_id"], fold_reg["array_sha256"]))
        w_hashes = (iw or {}).get("eval_matrix_hashes", {})
        w_dtypes = (iw or {}).get("eval_matrix_dtypes", {})
        g11_ok = (
            len(exp_hashes) == 17
            and all(w_hashes.get(c) == h for c, h in exp_hashes.items())
            and all(w_dtypes.get(c) == "float32" for c in exp_hashes)
        )

    add("G10_HELDOUT_IDENTITY", g10_ok, "Held-out source_row_id membership or order mismatch")
    add("G11_EVALUATION_IDENTITY", g11_ok, "Evaluation profile hash or dtype mismatch")
    add("G12_CONDITION_COVERAGE", g12_ok, "Incomplete 17-condition coverage")
    add("G13_NUMERICAL_VALIDITY", g13_ok, "Non-finite raw predictions")
    add("G14_TARGET_AND_UNITS", g14_ok, "MANwidth target hash mismatch or missing/invalid units")
    add("G15_NONNEGATIVE_POLICY", g15_ok, "Nonnegative clipping != max(0, raw)")

    return {
        "precommit_passed": all(g["passed"] for g in gates),
        "passed_count": sum(1 for g in gates if g["passed"]),
        "total_gates": len(gates),
        "gates": gates,
    }
