"""Isolated SG06 (MultiROCKET-HYDRA) Synthetic Technical Diagnostic Worker (.venv-signal-hydra)."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import pickle
import sys
import time
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _guard_synthetic_only(spec: Dict[str, Any]) -> None:
    for p_str in [spec.get("fit_npz", ""), spec.get("probe_npz", ""), spec.get("artifact_path", "")]:
        if any(bad in str(p_str) for bad in ["krkCMd_table", "M08A_2026", "M08AC_2026", "eval_matrices"]):
            raise ValueError(f"Actual scientific path forbidden in synthetic diagnostic worker: {p_str}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    _guard_synthetic_only(spec)

    jid = spec["job_id"]
    mode = spec["diagnostic_mode"]
    cfg = dict(spec["config"])
    art_path = Path(spec["artifact_path"])
    pr_npz = np.load(spec["probe_npz"])
    X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
    pr_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)
    if array_sha256(X_probe) != spec["expected_probe_sha256"]:
        raise ValueError("Synthetic probe hash mismatch")

    from aeon.regression.convolution_based import MultiRocketHydraRegressor

    records: List[Dict[str, Any]] = []
    n_fits = 0
    n_preds = 0
    t_fit_sec = 0.0
    t_pred_sec = 0.0

    def _rec_preds(submode: str, rep_id: int, y_arr: np.ndarray, art_sha: str, inp_dtype: str) -> None:
        nonlocal n_preds
        n_preds += 1
        for i in range(len(pr_ids)):
            records.append({
                "job_id": jid, "model_id": "SG06", "diagnostic_mode": submode,
                "synthetic_input_tier": spec["tier"], "synthetic_probe_id": int(pr_ids[i]),
                "repeat_id": rep_id, "artifact_or_context_id": art_sha,
                "prediction_value": float(y_arr[i]), "prediction_dtype": str(y_arr.dtype),
                "input_dtype": inp_dtype, "units_contract": "synthetic_um_equiv",
            })

    if mode in {"same_artifact_repeatability_and_persist", "tier_r_sg06_resource_and_repeat"}:
        fit_npz = np.load(spec["fit_npz"])
        X_fit = np.ascontiguousarray(fit_npz["X_fit"], dtype=np.float32)
        y_fit = np.ascontiguousarray(fit_npz["y_fit"], dtype=np.float64)
        if array_sha256(X_fit) != spec["expected_fit_sha256"]:
            raise ValueError("Synthetic fit hash mismatch")

        t0 = time.perf_counter()
        est = MultiRocketHydraRegressor(**cfg)
        est.fit(X_fit[:, None, :], y_fit)
        t_fit_sec = time.perf_counter() - t0
        n_fits = 1

        art_path.parent.mkdir(parents=True, exist_ok=True)
        with art_path.open("wb") as f:
            pickle.dump(est, f)
        art_sha = sha256_file(art_path)

        n_rep = 3 if mode == "same_artifact_repeatability_and_persist" else 2
        t1 = time.perf_counter()
        for r in range(n_rep):
            yp = np.asarray(est.predict(X_probe[:, None, :])).reshape(-1)
            _rec_preds("orig", r, yp, art_sha, str(X_probe.dtype))

        if mode == "tier_r_sg06_resource_and_repeat":
            with art_path.open("rb") as f:
                est_rel = pickle.load(f)
            for r in range(2):
                yp_r = np.asarray(est_rel.predict(X_probe[:, None, :])).reshape(-1)
                _rec_preds("reloaded", r, yp_r, art_sha, str(X_probe.dtype))
        t_pred_sec = time.perf_counter() - t1

    elif mode == "reloaded_artifact_repeatability":
        art_sha = sha256_file(art_path)
        with art_path.open("rb") as f:
            est = pickle.load(f)
        t1 = time.perf_counter()
        for r in range(3):
            yp = np.asarray(est.predict(X_probe[:, None, :])).reshape(-1)
            _rec_preds("reloaded", r, yp, art_sha, str(X_probe.dtype))
        t_pred_sec = time.perf_counter() - t1

    elif mode == "input_dtype_comparison":
        art_sha = sha256_file(art_path)
        with art_path.open("rb") as f:
            est = pickle.load(f)
        t1 = time.perf_counter()
        for dt_name, dt_np in [("float32", np.float32), ("float64", np.float64)]:
            X_in = np.ascontiguousarray(X_probe[:, None, :], dtype=dt_np)
            for r in range(2):
                yp = np.asarray(est.predict(X_in)).reshape(-1)
                _rec_preds(f"dtype_{dt_name}", r, yp, art_sha, dt_name)
        t_pred_sec = time.perf_counter() - t1

    elif mode == "memory_layout_comparison":
        art_sha = sha256_file(art_path)
        with art_path.open("rb") as f:
            est = pickle.load(f)
        t1 = time.perf_counter()
        for lay_name, order in [("C", "C"), ("F", "F")]:
            X_in = np.array(X_probe[:, None, :], dtype=np.float32, order=order)
            for r in range(2):
                yp = np.asarray(est.predict(X_in)).reshape(-1)
                _rec_preds(f"layout_{lay_name}", r, yp, art_sha, "float32")
        t_pred_sec = time.perf_counter() - t1

    elif mode == "threading_comparison":
        art_sha = sha256_file(art_path)
        with art_path.open("rb") as f:
            est = pickle.load(f)
        t1 = time.perf_counter()
        for t_mode, nj in [("njobs_16", 16), ("njobs_1", 1)]:
            est.n_jobs = nj
            for r in range(2):
                yp = np.asarray(est.predict(X_probe[:, None, :])).reshape(-1)
                _rec_preds(t_mode, r, yp, art_sha, "float32")
        t_pred_sec = time.perf_counter() - t1

    pred_out = Path(spec["predictions_csv"])
    pred_out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_csv(pred_out, index=False, compression="gzip", float_format="%.17g")

    Path(spec["worker_json"]).write_text(
        json.dumps({
            "status": "COMPLETE", "job_id": jid, "model_id": "SG06",
            "n_fits": n_fits, "n_preds": n_preds, "fit_sec": t_fit_sec, "predict_sec": t_pred_sec,
            "artifact_sha256": sha256_file(art_path),
        }, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
