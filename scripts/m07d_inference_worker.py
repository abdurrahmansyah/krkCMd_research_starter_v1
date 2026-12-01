"""Isolated M07D Inference Worker: reloads verified artifact, asserts eval matrix hashes & row orders, never touches MANwidth."""

from __future__ import annotations

import argparse
import hashlib
import json
import pickle
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd

from src.evaluation.m07d_provenance import verify_matrix_identity
from src.features.m07a_representations import apply_representation

CONDITIONS = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40",
    "P09_bright_p40", "P10_contrast_06", "P11_gamma_07", "P12_gamma_15",
    "P13_illum_grad_20", "P14_impulse_002", "P15_downsample_4", "P16_combined",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--m07a-dir", required=True)
    ap.add_argument("--variant-id", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--fold-id", type=int, required=True)
    ap.add_argument("--artifact-path", required=True)
    ap.add_argument("--expected-art-sha", required=True)
    ap.add_argument("--eval-fp-json", required=True)
    args = ap.parse_args()

    t0 = time.monotonic()
    run_dir = Path(args.run_dir)
    m07a_dir = Path(args.m07a_dir)
    vid, mid, k = args.variant_id, args.model_id, args.fold_id
    art_path = Path(args.artifact_path)
    assert sha256_file(art_path) == args.expected_art_sha.upper(), "Artifact SHA mismatch before inference!"

    fp_a = json.loads(Path(args.eval_fp_json).read_text(encoding="utf-8"))[f"fold_{k}"]
    clean_ids_ref = np.load(m07a_dir / "authorized_data" / f"fold_{k}_CLEAN.npz")["source_row_id"]

    if mid == "HY03":
        import torch
        from src.evaluation.m07c_hy03_persistence import predict_profiles_um
        from src.evaluation.m07c_hy03_persistence_v1_1 import load_hy03_v11_artifact
        device = torch.device("cuda:0")
        arch_alias = "HY03-V01" if "SINGLE_RAW" in vid else "HY03-V04"
        model, std, _ = load_hy03_v11_artifact(art_path, arch_alias, device)
    else:
        with art_path.open("rb") as f:
            est = pickle.load(f)["estimator"]

    pred_dfs = []
    cond_hashes = {}
    for cid in CONDITIONS:
        c_npz = np.load(m07a_dir / "authorized_data" / f"fold_{k}_{cid}.npz")
        X_eval = c_npz["X"]
        ev_ids = c_npz["source_row_id"]
        obs_sha = verify_matrix_identity(
            X_eval, ev_ids,
            expected_array_sha=fp_a[cid]["condition_sha256"],
            expected_ids=clean_ids_ref,
            expected_dtype="float32",
            label=f"{vid}_fold_{k}_{cid}",
        )
        cond_hashes[cid] = obs_sha

        if mid == "HY03":
            y_raw, _ = predict_profiles_um(model, X_eval, arch_alias, std, device, batch_size=128)
        else:
            X_feat = apply_representation(X_eval, "RP05")
            y_raw = np.asarray(est.predict(X_feat), dtype=np.float64).reshape(-1)
        y_nonneg = np.maximum(y_raw, 0.0)
        pred_dfs.append(pd.DataFrame({
            "variant_id": vid, "model_id": mid, "fold_id": k, "condition_id": cid,
            "source_row_id": ev_ids, "y_pred_raw_um": y_raw, "y_pred_nonnegative_um": y_nonneg,
        }))

    pred_out = pd.concat(pred_dfs, ignore_index=True)
    raw_pred_path = run_dir / "predictions" / f"{vid}__fold_{k}__raw.csv.gz"
    raw_pred_path.parent.mkdir(parents=True, exist_ok=True)
    pred_out.to_csv(raw_pred_path, index=False, compression="gzip")

    att_dir = run_dir / "execution" / vid / f"fold_{k}" / "attempt_001"
    (att_dir / "inf_worker_result.json").write_text(json.dumps({
        "status": "COMPLETE", "variant_id": vid, "fold_id": k,
        "artifact_sha256": args.expected_art_sha, "conditions_completed": len(CONDITIONS),
        "cond_hashes": cond_hashes, "prediction_rows": len(pred_out),
        "raw_pred_path": str(raw_pred_path), "raw_pred_sha256": sha256_file(raw_pred_path),
        "inf_sec": time.monotonic() - t0,
    }, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
