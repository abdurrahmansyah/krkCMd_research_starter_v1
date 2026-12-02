"""Isolated label-free M08A-C inference worker (never receives held-out targets)."""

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
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m07a_representations import apply_representation

ALLOWED_INF_SPEC_KEYS = {
    "run_id", "pipeline_id", "model_id", "fold_id", "attempt_id",
    "representation", "artifact_path", "expected_artifact_sha256",
    "synthetic_probe_npz_path", "expected_probe_hash", "y_probe_orig",
    "reload_probe_csv", "label_free_eval_inputs", "raw_predictions_csv", "inf_worker_json",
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


def validate_inference_spec(spec: Dict[str, Any]) -> None:
    extra = set(spec.keys()) - ALLOWED_INF_SPEC_KEYS
    if extra:
        raise ValueError(f"Forbidden/unexpected inference spec fields: {sorted(extra)}")
    for k, v in spec.items():
        if isinstance(v, str) and ("y_val" in v or "MANwidth" in v or "target" in v.lower()):
            raise ValueError(f"Target reference forbidden in inference worker spec field '{k}': {v}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    validate_inference_spec(spec)

    art_path = Path(spec["artifact_path"])
    if not art_path.is_file():
        raise FileNotFoundError(f"Artifact missing on reload: {art_path}")
    actual_art_sha = sha256_file(art_path)
    if actual_art_sha != spec["expected_artifact_sha256"]:
        raise ValueError(f"Artifact SHA-256 mismatch: {actual_art_sha} != {spec['expected_artifact_sha256']}")

    with art_path.open("rb") as f:
        est = pickle.load(f)

    rep = spec["representation"]
    probe_npz = np.load(spec["synthetic_probe_npz_path"])
    if any(k in probe_npz for k in ("y_val", "MANwidth", "y_true")):
        raise ValueError("Target array forbidden inside synthetic probe NPZ")
    X_probe_raw = np.ascontiguousarray(probe_npz["X_probe"], dtype=np.float32)
    probe_sha = array_sha256(X_probe_raw)
    if probe_sha != spec["expected_probe_hash"]:
        raise ValueError(f"Synthetic probe hash mismatch: {probe_sha} != {spec['expected_probe_hash']}")

    X_probe_feat = apply_representation(X_probe_raw, rep)
    y_probe_reload = np.asarray(est.predict(X_probe_feat), dtype=np.float64).reshape(-1)
    y_probe_orig = np.asarray(spec["y_probe_orig"], dtype=np.float64)

    probe_csv = Path(spec["reload_probe_csv"])
    probe_csv.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({
        "probe_row_id": np.arange(len(y_probe_orig), dtype=np.int64),
        "y_probe_orig": y_probe_orig,
        "y_probe_reload": y_probe_reload,
        "abs_diff": np.abs(y_probe_orig - y_probe_reload),
        "units": "um",
    }).to_csv(probe_csv, index=False, float_format="%.17g")

    t0 = time.perf_counter()
    eval_hashes = {}
    eval_dtypes = {}
    pred_frames = []

    for item in spec["label_free_eval_inputs"]:
        cid = item["condition_id"]
        npz = np.load(item["npz_path"])
        # Strict label-free enforcement
        forbidden = [k for k in ("y_val", "MANwidth", "AEDwidth", "DLMwidth", "y_true") if k in npz]
        if forbidden:
            raise ValueError(f"Label-containing eval NPZ rejected by label-free worker: {forbidden}")
        X_val = npz["X_val"]
        ids = np.ascontiguousarray(npz["source_row_id"], dtype=np.int64)
        x_sha = array_sha256(X_val)
        id_sha = array_sha256(ids)
        if x_sha != item["array_sha256"]:
            raise ValueError(f"Eval X hash mismatch for {cid}: {x_sha} != {item['array_sha256']}")
        if id_sha != item["source_row_id_sha256"]:
            raise ValueError(f"Eval IDs hash mismatch for {cid}: {id_sha} != {item['source_row_id_sha256']}")

        eval_hashes[cid] = x_sha
        eval_dtypes[cid] = str(X_val.dtype)

        X_feat = apply_representation(X_val, rep)
        y_raw = np.asarray(est.predict(X_feat), dtype=np.float64).reshape(-1)
        pred_frames.append(
            pd.DataFrame({
                "pipeline_id": spec["pipeline_id"],
                "model_id": spec["model_id"],
                "fold_id": int(spec["fold_id"]),
                "condition_id": cid,
                "source_row_id": ids,
                "y_pred_raw_um": y_raw,
                "units": "um",
                "attempt_id": spec["attempt_id"],
                "artifact_sha256": actual_art_sha,
            })
        )

    predict_sec = time.perf_counter() - t0
    raw_df = pd.concat(pred_frames, ignore_index=True)
    raw_out = Path(spec["raw_predictions_csv"])
    raw_out.parent.mkdir(parents=True, exist_ok=True)
    raw_df.to_csv(raw_out, index=False, compression="gzip", float_format="%.17g")

    atomic_write_json(
        Path(spec["inf_worker_json"]),
        {
            "status": "COMPLETE",
            "run_id": spec["run_id"],
            "pipeline_id": spec["pipeline_id"],
            "fold_id": int(spec["fold_id"]),
            "attempt_id": spec["attempt_id"],
            "artifact_sha256": actual_art_sha,
            "probe_sha256": probe_sha,
            "inference_used_reloaded_artifact": True,
            "eval_matrix_hashes": eval_hashes,
            "eval_matrix_dtypes": eval_dtypes,
            "n_raw_rows": int(len(raw_df)),
            "predict_sec": float(predict_sec),
        },
    )


if __name__ == "__main__":
    main()
