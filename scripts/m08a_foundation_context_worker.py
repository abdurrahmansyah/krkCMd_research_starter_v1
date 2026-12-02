"""Isolated M08A foundation context worker for FM03 TabICLv2 (runs inside .venv-foundation)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
from typing import Any, Dict

import numpy as np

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


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    cfg = dict(spec["config"])
    artifact_path = Path(spec["artifact_path"])
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    worker_out = Path(spec["train_worker_json"])

    tr_npz = np.load(spec["train_npz_path"])
    X_raw = np.ascontiguousarray(tr_npz["X_tr_clean"], dtype=np.float32)
    y_tr = np.ascontiguousarray(tr_npz["y_tr_clean"], dtype=np.float64)

    actual_x_sha = array_sha256(X_raw)
    actual_y_sha = array_sha256(y_tr)
    if actual_x_sha != spec["expected_fit_pop_hash"]:
        raise ValueError(f"Training X hash mismatch: {actual_x_sha} != {spec['expected_fit_pop_hash']}")
    if actual_y_sha != spec["expected_fit_y_hash"]:
        raise ValueError(f"Training y hash mismatch: {actual_y_sha} != {spec['expected_fit_y_hash']}")

    probe_npz = np.load(spec["probe_npz_path"])
    X_probe = np.ascontiguousarray(probe_npz["X_val"][:64], dtype=np.float32)

    import torch
    from tabicl import TabICLRegressor

    if not torch.cuda.is_available():
        raise RuntimeError("BLOCKED_CUDA: CUDA required for FM03 TabICLv2")
    torch.cuda.init()
    torch.cuda.reset_peak_memory_stats(0)

    t0 = time.perf_counter()
    est = TabICLRegressor(**cfg)
    est.fit(X_raw, y_tr)
    torch.cuda.synchronize()
    y_probe = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
    torch.cuda.synchronize()
    train_sec = time.perf_counter() - t0
    peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))

    # Persist verified context bundle (.npz) for reloaded inference
    np.savez(
        artifact_path,
        X_tr_full=X_raw,
        y_tr_full=y_tr,
        config_json=np.array(json.dumps(cfg, sort_keys=True)),
    )
    art_sha = sha256_file(artifact_path)

    atomic_write_json(
        worker_out,
        {
            "status": "COMPLETE",
            "pipeline_id": spec["pipeline_id"],
            "model_id": "FM03",
            "fold_id": spec["fold_id"],
            "config_sha256": spec["config_sha256"],
            "fit_pop_hash": actual_x_sha,
            "fit_y_hash": actual_y_sha,
            "n_fit_rows": int(X_raw.shape[0]),
            "heldout_contamination": False,
            "actual_epochs": None,
            "device": "cuda:0",
            "peak_cuda_alloc_mb": peak_cuda_alloc_mb,
            "train_sec": float(train_sec),
            "artifact_path": str(artifact_path),
            "artifact_sha256": art_sha,
            "artifact_has_fitted_state": True,
            "y_probe_train": [float(v) for v in y_probe],
        },
    )


if __name__ == "__main__":
    main()
