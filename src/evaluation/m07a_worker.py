"""
src/evaluation/m07a_worker.py

Isolated per-environment training, atomic fitted-state persistence, reload
verification, and clean+corrupted inference worker for M07A.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pickle
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.features.m07a_representations import REPRESENTATION_SPECS, apply_representation


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _array_sha256(arr: np.ndarray) -> str:
    c_arr = np.ascontiguousarray(arr)
    header = f"{c_arr.shape}|{c_arr.dtype.str}|".encode("utf-8")
    return hashlib.sha256(header + c_arr.tobytes()).hexdigest().upper()


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def _atomic_save_pickle(path: Path, obj: Any) -> Dict[str, Any]:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as f:
        pickle.dump(obj, f)
    tmp.replace(path)
    return {"path": str(path), "size_bytes": int(path.stat().st_size), "sha256": _sha256_file(path)}


def _build_estimator(model_id: str, cfg: Dict[str, Any], synthetic_reduced: bool = False):
    c = dict(cfg)
    if model_id == "ML01":
        from sklearn.ensemble import ExtraTreesRegressor
        if synthetic_reduced:
            c["n_estimators"] = 10
        return ExtraTreesRegressor(**c), "cpu"
    if model_id == "ML05":
        import lightgbm as lgb
        if synthetic_reduced:
            c["n_estimators"] = 10
            c["min_child_samples"] = 5
        return lgb.LGBMRegressor(**c), "cpu"
    if model_id == "ML06":
        from catboost import CatBoostRegressor
        if synthetic_reduced:
            c["iterations"] = 20
        return CatBoostRegressor(**c), "cpu"
    if model_id == "DL03":
        import torch
        from pytabkit import RealMLP_TD_Regressor
        if synthetic_reduced:
            c["n_epochs"] = 3
            c["batch_size"] = 32
        if torch.cuda.is_available():
            torch.cuda.init()
            torch.cuda.reset_peak_memory_stats(0)
        return RealMLP_TD_Regressor(**c), "cuda:0" if torch.cuda.is_available() else "cpu"
    raise ValueError(f"Unsupported M07A model_id: {model_id}")


def _gpu_stats() -> Tuple[Optional[float], Optional[float]]:
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.synchronize()
            return (
                round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3),
                round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3),
            )
    except Exception:
        pass
    return None, None


def run_synthetic_compat(model_id: str, cfg: Dict[str, Any], out_dir: Path) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(42)
    X_tr = rng.uniform(0.0, 255.0, size=(64, 501)).astype(np.float32)
    y_tr = rng.uniform(0.0, 200.0, size=(64,)).astype(np.float64)
    X_ev = rng.uniform(0.0, 255.0, size=(16, 501)).astype(np.float32)

    rows: List[Dict[str, Any]] = []
    for rep_code, spec in REPRESENTATION_SPECS.items():
        try:
            Xr_tr = apply_representation(X_tr, rep_code)
            Xr_ev = apply_representation(X_ev, rep_code)
            assert Xr_tr.shape == (64, spec["output_dim"])
            est, dev = _build_estimator(model_id, cfg, synthetic_reduced=True)
            est.fit(Xr_tr, y_tr)
            pred_mem = np.asarray(est.predict(Xr_ev), dtype=np.float64).reshape(-1)

            pkl_path = out_dir / f"{model_id}__{rep_code}_compat.pkl"
            art_meta = _atomic_save_pickle(pkl_path, est)
            with pkl_path.open("rb") as f:
                est_rel = pickle.load(f)
            pred_rel = np.asarray(est_rel.predict(Xr_ev), dtype=np.float64).reshape(-1)
            reload_diff = float(np.max(np.abs(pred_mem - pred_rel)))
            ok = (pred_rel.shape == (16,)) and bool(np.isfinite(pred_rel).all()) and (reload_diff <= 1e-5)
            rows.append({
                "model_id": model_id,
                "representation_code": rep_code,
                "representation_id": spec["representation_id"],
                "input_dim": spec["output_dim"],
                "device": dev,
                "artifact_size_bytes": art_meta["size_bytes"],
                "reload_max_diff": reload_diff,
                "status": "SYNTHETIC_COMPATIBILITY_PASS" if ok else "BLOCKED_RELOAD",
            })
        except Exception as exc:
            rows.append({
                "model_id": model_id,
                "representation_code": rep_code,
                "representation_id": spec["representation_id"],
                "input_dim": spec["output_dim"],
                "device": "error",
                "artifact_size_bytes": 0,
                "reload_max_diff": None,
                "status": "FAILED",
                "error": str(exc),
            })
    return rows


def run_fold_variant(
    *,
    run_dir: Path,
    model_id: str,
    rep_code: str,
    fold_id: int,
    cfg: Dict[str, Any],
    conditions: List[str],
) -> Dict[str, Any]:
    variant_id = f"{model_id}__{rep_code}"
    att_dir = run_dir / "execution" / variant_id / f"fold_{fold_id}" / "attempt_001"
    if (att_dir / "worker_result.json").exists():
        return json.loads((att_dir / "worker_result.json").read_text(encoding="utf-8"))
    att_dir.mkdir(parents=True, exist_ok=True)

    fold_npz = np.load(run_dir / "authorized_data" / f"fold_{fold_id}_train_only.npz")
    X_tr = fold_npz["X_train"].astype(np.float32)
    y_tr = fold_npz["y_train"].astype(np.float64)
    tr_ids = fold_npz["source_row_id"].astype(np.int64)

    t_rep0 = time.perf_counter()
    Xr_tr = apply_representation(X_tr, rep_code)
    rep_train_sec = time.perf_counter() - t_rep0

    est, dev = _build_estimator(model_id, cfg, synthetic_reduced=False)
    t_fit0 = time.perf_counter()
    est.fit(Xr_tr, y_tr)
    fit_sec = time.perf_counter() - t_fit0

    # Synthetic probe before save
    rng = np.random.default_rng(777)
    X_probe = apply_representation(rng.uniform(0.0, 255.0, size=(16, 501)).astype(np.float32), rep_code)
    probe_before = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)

    art_path = run_dir / "artifacts" / f"{variant_id}__fold_{fold_id}.pkl"
    t_save0 = time.perf_counter()
    art_meta = _atomic_save_pickle(art_path, est)
    save_sec = time.perf_counter() - t_save0

    t_load0 = time.perf_counter()
    with art_path.open("rb") as f:
        est_rel = pickle.load(f)
    load_sec = time.perf_counter() - t_load0

    probe_after = np.asarray(est_rel.predict(X_probe), dtype=np.float64).reshape(-1)
    reload_diff = float(np.max(np.abs(probe_before - probe_after)))
    if reload_diff > 1e-5:
        raise RuntimeError(f"Reload parity failed for {variant_id} fold {fold_id}: {reload_diff}")

    fps = json.loads((run_dir / "perturbations" / "M07A_CORRUPTION_FINGERPRINTS.json").read_text(encoding="utf-8"))
    cond_preds: Dict[str, np.ndarray] = {}
    cond_timings: Dict[str, Dict[str, float]] = {}
    eval_ids_ref: Optional[np.ndarray] = None

    for cid in conditions:
        c_npz = np.load(run_dir / "authorized_data" / f"fold_{fold_id}_{cid}.npz")
        X_ev = c_npz["X"].astype(np.float32)
        ev_ids = c_npz["source_row_id"].astype(np.int64)
        if eval_ids_ref is None:
            eval_ids_ref = ev_ids
        actual_sha = _array_sha256(X_ev)
        exp_sha = fps[f"fold_{fold_id}"][cid]["condition_sha256"]
        if actual_sha != exp_sha:
            raise RuntimeError(f"Condition fingerprint mismatch fold {fold_id} {cid}: {actual_sha} != {exp_sha}")

        t_r0 = time.perf_counter()
        Xr_ev = apply_representation(X_ev, rep_code)
        r_sec = time.perf_counter() - t_r0

        t_p0 = time.perf_counter()
        yp = np.asarray(est_rel.predict(Xr_ev), dtype=np.float64).reshape(-1)
        p_sec = time.perf_counter() - t_p0
        if yp.shape != (len(ev_ids),) or not bool(np.isfinite(yp).all()):
            raise RuntimeError(f"Invalid prediction output for {variant_id} fold {fold_id} {cid}")
        cond_preds[cid] = yp
        cond_timings[cid] = {"rep_sec": round(r_sec, 4), "pred_sec": round(p_sec, 4)}

    pa, pr = _gpu_stats()
    pred_npz_path = att_dir / "fold_predictions.npz"
    np.savez(pred_npz_path, source_row_id=eval_ids_ref, **{f"pred__{c}": v for c, v in cond_preds.items()})

    wres = {
        "status": "COMPLETE",
        "model_id": model_id,
        "representation_code": rep_code,
        "representation_id": REPRESENTATION_SPECS[rep_code]["representation_id"],
        "variant_id": variant_id,
        "fold_id": int(fold_id),
        "train_rows": int(len(tr_ids)),
        "eval_rows": int(len(eval_ids_ref)),
        "input_dim": int(Xr_tr.shape[1]),
        "device": dev,
        "rep_train_sec": round(rep_train_sec, 4),
        "fit_sec": round(fit_sec, 4),
        "save_sec": round(save_sec, 4),
        "load_sec": round(load_sec, 4),
        "reload_probe_max_diff": reload_diff,
        "artifact_path": art_meta["path"],
        "artifact_size_bytes": art_meta["size_bytes"],
        "artifact_sha256": art_meta["sha256"],
        "peak_cuda_alloc_mb": pa,
        "peak_cuda_res_mb": pr,
        "conditions_completed": len(conditions),
        "cond_timings": cond_timings,
    }
    _atomic_write_json(att_dir / "worker_result.json", wres)
    return wres


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--mode", required=True, choices=["synthetic_compat", "run_fold_variant"])
    ap.add_argument("--rep-code", default="")
    ap.add_argument("--fold-id", type=int, default=-1)
    ap.add_argument("--conditions", default="")
    args = ap.parse_args()

    run_dir = Path(args.run_dir)
    reg = yaml.safe_load((run_dir / "configurations" / "M07A_FROZEN_MODEL_CONFIGURATION_REGISTER.yaml").read_text(encoding="utf-8"))
    cfg = reg["models"][args.model_id]["config"]

    if args.mode == "synthetic_compat":
        out_dir = run_dir / "synthetic_tests" / "compat_tmp"
        out_dir.mkdir(parents=True, exist_ok=True)
        rows = run_synthetic_compat(args.model_id, cfg, out_dir)
        _atomic_write_json(run_dir / "synthetic_tests" / f"{args.model_id}_compat.json", {"rows": rows})
        print(json.dumps({"model_id": args.model_id, "passed": sum(1 for r in rows if r["status"] == "SYNTHETIC_COMPATIBILITY_PASS")}))
        return

    conds = [c.strip() for c in args.conditions.split(",") if c.strip()]
    res = run_fold_variant(
        run_dir=run_dir,
        model_id=args.model_id,
        rep_code=args.rep_code,
        fold_id=args.fold_id,
        cfg=cfg,
        conditions=conds,
    )
    print(json.dumps({"variant_id": res["variant_id"], "fold_id": res["fold_id"], "status": res["status"], "fit_sec": res["fit_sec"]}))


if __name__ == "__main__":
    main()
