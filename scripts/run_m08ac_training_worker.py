"""Isolated M08A-C training worker (ML01 ExtraTrees & DL03 RealMLP only; synthetic probe only, zero heldout access)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import pickle
import sys
import time
from typing import Any, Dict

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m07a_representations import apply_representation

ALLOWED_SPEC_KEYS = {
    "run_id", "pipeline_id", "model_id", "fold_id", "attempt_id",
    "representation", "augmentation", "epochs", "config", "config_sha256",
    "train_npz_path", "synthetic_probe_npz_path", "expected_fit_pop_hash",
    "expected_fit_y_hash", "expected_probe_hash", "artifact_path", "train_worker_json",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def validate_training_spec(spec: Dict[str, Any]) -> None:
    extra = set(spec.keys()) - ALLOWED_SPEC_KEYS
    if extra:
        raise ValueError(f"Forbidden/unexpected training spec fields: {sorted(extra)}")
    for k, v in spec.items():
        if isinstance(v, str) and ("eval_matrices" in v or "y_val" in v or "heldout" in v.lower()):
            raise ValueError(f"Held-out path forbidden in training worker spec field '{k}': {v}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    validate_training_spec(spec)

    model_id = spec["model_id"]
    rep = spec["representation"]
    cfg = dict(spec["config"])
    artifact_path = Path(spec["artifact_path"])
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    worker_out = Path(spec["train_worker_json"])

    tr_npz = np.load(spec["train_npz_path"])
    X_raw = np.ascontiguousarray(tr_npz["X_tr_full"], dtype=np.float32)
    y_tr = np.ascontiguousarray(tr_npz["y_tr_full"], dtype=np.float64)

    actual_x_sha = array_sha256(X_raw)
    actual_y_sha = array_sha256(y_tr)
    if actual_x_sha != spec["expected_fit_pop_hash"]:
        raise ValueError(f"Training X hash mismatch: {actual_x_sha} != {spec['expected_fit_pop_hash']}")
    if actual_y_sha != spec["expected_fit_y_hash"]:
        raise ValueError(f"Training y hash mismatch: {actual_y_sha} != {spec['expected_fit_y_hash']}")

    probe_npz = np.load(spec["synthetic_probe_npz_path"])
    X_probe_raw = np.ascontiguousarray(probe_npz["X_probe"], dtype=np.float32)
    if array_sha256(X_probe_raw) != spec["expected_probe_hash"]:
        raise ValueError("Synthetic probe hash mismatch in training worker")

    t0 = time.perf_counter()
    actual_epochs = spec.get("epochs")
    device_used = "cpu"
    peak_cuda_alloc_mb = None
    pkg_version = None

    if model_id == "ML01":
        import sklearn
        from sklearn.ensemble import ExtraTreesRegressor

        pkg_version = sklearn.__version__
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = ExtraTreesRegressor(**cfg)
        est.fit(X_feat, y_tr)
        y_probe_orig = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)
        fitted_meta = {"estimator_class": "ExtraTreesRegressor", "n_estimators": len(est.estimators_), "n_features_in": int(est.n_features_in_)}

    elif model_id == "DL03":
        import torch
        import pytabkit
        from pytabkit import RealMLP_TD_Regressor

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for DL03 RealMLP")
        pkg_version = getattr(pytabkit, "__version__", "unknown")
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)
        device_used = str(cfg.get("device", "cuda:0"))
        if not device_used.startswith("cuda"):
            raise RuntimeError(f"CPU fallback rejected for DL03: {device_used}")

        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = RealMLP_TD_Regressor(**cfg)
        est.fit(X_feat, y_tr)
        torch.cuda.synchronize()
        y_probe_orig = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        torch.cuda.synchronize()
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
        actual_epochs = int(cfg.get("n_epochs", 140))
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)
        fitted_meta = {"estimator_class": "RealMLP_TD_Regressor", "n_epochs": actual_epochs, "n_features_in": int(X_feat.shape[1])}
    else:
        raise ValueError(f"Unauthorized model_id for M08A-C: {model_id}")

    train_sec = time.perf_counter() - t0
    art_sha = sha256_file(artifact_path)

    atomic_write_json(
        worker_out,
        {
            "status": "COMPLETE",
            "run_id": spec["run_id"],
            "pipeline_id": spec["pipeline_id"],
            "model_id": model_id,
            "fold_id": spec["fold_id"],
            "attempt_id": spec["attempt_id"],
            "config_sha256": spec["config_sha256"],
            "fit_pop_hash": actual_x_sha,
            "fit_y_hash": actual_y_sha,
            "n_fit_rows": int(X_raw.shape[0]),
            "heldout_contamination": False,
            "actual_epochs": actual_epochs,
            "device": device_used,
            "package_version": pkg_version,
            "peak_cuda_alloc_mb": peak_cuda_alloc_mb,
            "train_sec": float(train_sec),
            "artifact_path": str(artifact_path),
            "artifact_sha256": art_sha,
            "artifact_has_fitted_state": True,
            "fitted_meta": fitted_meta,
            "y_probe_orig": [float(v) for v in y_probe_orig],
        },
    )


if __name__ == "__main__":
    main()
