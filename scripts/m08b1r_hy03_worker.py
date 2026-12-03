"""Isolated M08B1-R HY03 Existing-Artifact Recovery Worker (.venv-deep, ZERO fitting/training paths)."""

from __future__ import annotations

import argparse
import gc
import hashlib
import json
from pathlib import Path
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


def _compute_loaded_fingerprint(model, standardizer, variant_id: str) -> str:
    h = hashlib.sha256()
    h.update(variant_id.encode("utf-8"))
    for k in sorted(model.state_dict().keys()):
        t = model.state_dict()[k].detach().cpu().contiguous()
        h.update(k.encode("utf-8"))
        h.update(str(tuple(t.shape)).encode("utf-8"))
        h.update(str(t.dtype).encode("utf-8"))
        h.update(t.numpy().tobytes())
    h.update(json.dumps(standardizer.to_dict(), sort_keys=True).encode("utf-8"))
    return h.hexdigest()


def _verify_loaded_state(model, standardizer, expected_mean: float, expected_std: float) -> Dict[str, Any]:
    import torch
    trainable_params = int(sum(p.numel() for p in model.parameters() if p.requires_grad))
    if trainable_params != 63169:
        raise ValueError(f"Expected 63169 trainable params, got {trainable_params}")

    # Verify 250x8 fixed deterministic pooling buffer (256 nonzero entries = 1/32)
    pool_buf = None
    for name, buf in model.named_buffers():
        if tuple(buf.shape) == (250, 8):
            pool_buf = buf.detach().cpu().numpy()
            break
    if pool_buf is None:
        raise ValueError("Missing 250x8 deterministic pooling buffer")
    nz = int(np.sum(pool_buf != 0.0))
    if nz != 256 or not np.allclose(pool_buf[pool_buf != 0.0], 1.0 / 32.0, atol=1e-7):
        raise ValueError(f"Pooling buffer numerical mismatch: nz={nz}")

    std_dict = standardizer.to_dict()
    mean_ok = abs(float(std_dict["mean"]) - expected_mean) <= 1e-9
    std_ok = abs(float(std_dict["std"]) - expected_std) <= 1e-9
    if not (mean_ok and std_ok):
        raise ValueError(f"TargetStandardizer mismatch: {std_dict} vs ({expected_mean}, {expected_std})")

    return {"trainable_params": trainable_params, "pooling_buffer_verified": True, "standardizer_verified": True}


def _wait_and_verify_g08_token(handshake_path: Path, spec: Dict[str, Any], load_b_fp: str, timeout_sec: float = 180.0) -> str:
    t0 = time.monotonic()
    while (time.monotonic() - t0) < timeout_sec:
        if handshake_path.is_file():
            tok = json.loads(handshake_path.read_text(encoding="utf-8"))
            tok_copy = {k: v for k, v in tok.items() if k != "token_sha256"}
            exp_sha = hashlib.sha256(json.dumps(tok_copy, sort_keys=True).encode("utf-8")).hexdigest()
            if tok.get("token_sha256") != exp_sha:
                raise ValueError("G08 continuation token SHA-256 mismatch!")
            if (
                tok.get("run_id") != spec["run_id"]
                or tok.get("attempt_id") != spec["attempt_id"]
                or tok.get("pipeline_id") != spec["pipeline_id"]
                or int(tok.get("fold_id", -1)) != int(spec["fold_id"])
                or tok.get("original_artifact_sha256") != spec["expected_artifact_sha256"]
                or tok.get("load_b_fitted_state_fingerprint") != load_b_fp
            ):
                raise ValueError("G08 continuation token identity/fingerprint mismatch!")
            dec = str(tok.get("decision", "")).upper()
            if dec in ("PROCEED", "ABORT"):
                return dec
        time.sleep(0.1)
    raise TimeoutError(f"Timed out waiting for G08 handshake at {handshake_path}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    attempt_dir = Path(spec["attempt_dir"])
    attempt_dir.mkdir(parents=True, exist_ok=True)

    import torch
    from src.evaluation.m07c_hy03_persistence import predict_profiles_um
    from src.evaluation.m07c_hy03_persistence_v1_1 import load_hy03_v11_artifact

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA required for HY03 recovery")
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False

    torch.cuda.init()
    torch.cuda.reset_peak_memory_stats(0)
    device = torch.device("cuda:0")

    art_path = Path(spec["artifact_path"])
    art_sha = sha256_file(art_path)
    if art_sha != spec["expected_artifact_sha256"]:
        raise ValueError(f"Artifact SHA-256 mismatch: {art_sha}")

    with np.load(spec["probe_npz_path"]) as pr_npz:
        X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
        synth_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)
    if array_sha256(X_probe) != spec["expected_probe_sha256"]:
        raise ValueError("Synthetic probe SHA-256 mismatch")

    variant_id = str(spec["variant_id"])
    exp_mean = float(spec["expected_y_mean"])
    exp_std = float(spec["expected_y_std"])

    # Load A
    t0 = time.monotonic()
    model_a, std_a, _meta_a = load_hy03_v11_artifact(art_path, variant_id=variant_id, device=device)
    model_a.eval()
    info_a = _verify_loaded_state(model_a, std_a, exp_mean, exp_std)
    fp_a = _compute_loaded_fingerprint(model_a, std_a, variant_id)
    with torch.inference_mode():
        pred_a, _ = predict_profiles_um(model_a, X_probe, variant_id, std_a, device=device)
    pred_a = np.asarray(pred_a, dtype=np.float64).reshape(-1)
    del model_a
    gc.collect()
    torch.cuda.empty_cache()

    # Load B (kept alive through G08 and held-out inference)
    model_b, std_b, _meta_b = load_hy03_v11_artifact(art_path, variant_id=variant_id, device=device)
    model_b.eval()
    info_b = _verify_loaded_state(model_b, std_b, exp_mean, exp_std)
    fp_b = _compute_loaded_fingerprint(model_b, std_b, variant_id)
    if fp_a != fp_b:
        raise ValueError(f"Load A vs Load B fitted-state fingerprint mismatch: {fp_a} != {fp_b}")
    with torch.inference_mode():
        pred_b, _ = predict_profiles_um(model_b, X_probe, variant_id, std_b, device=device)
    pred_b = np.asarray(pred_b, dtype=np.float64).reshape(-1)
    probe_sec = time.monotonic() - t0

    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_a}).to_csv(attempt_dir / "probe_A.csv", index=False, float_format="%.17g")
    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_b}).to_csv(attempt_dir / "probe_B.csv", index=False, float_format="%.17g")

    (attempt_dir / "probe_summary.json").write_text(
        json.dumps(
            {
                "run_id": spec["run_id"],
                "attempt_id": spec["attempt_id"],
                "slot_id": spec["slot_id"],
                "fold_id": int(spec["fold_id"]),
                "artifact_sha256": art_sha,
                "variant_id": variant_id,
                "loads_completed": 2,
                "probe_calls_completed": 2,
                "load_b_kept_alive": True,
                "load_a_trainable_params": info_a["trainable_params"],
                "load_b_trainable_params": info_b["trainable_params"],
                "pooling_buffer_verified": info_b["pooling_buffer_verified"],
                "standardizer_verified": info_b["standardizer_verified"],
                "load_a_fingerprint": fp_a,
                "load_b_fingerprint": fp_b,
                "load_a_vs_b_max_diff_um": float(np.max(np.abs(pred_a - pred_b))),
                "probe_wall_sec": float(probe_sec),
                "peak_cuda_alloc_mb": float(torch.cuda.max_memory_allocated(0) / (1024 ** 2)),
                "peak_cuda_reserved_mb": float(torch.cuda.max_memory_reserved(0) / (1024 ** 2)),
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    decision = _wait_and_verify_g08_token(attempt_dir / "g08_handshake.json", spec, fp_b)
    if decision != "PROCEED":
        del model_b
        gc.collect()
        torch.cuda.empty_cache()
        sys.exit(2)

    # Label-free 17-condition held-out inference using live Load B
    t_inf0 = time.monotonic()
    frames: List[pd.DataFrame] = []
    for item in spec["eval_matrices"]:
        cond = item["condition_id"]
        ep = Path(item["new_matrix_path"])
        with np.load(ep) as d:
            for forbidden in ("y", "y_true", "y_val", "target", "label", "width_um", "MANwidth"):
                if forbidden in d.files:
                    raise ValueError(f"Forbidden label key {forbidden} in {ep}")
            X_val = np.ascontiguousarray(d["X_val"], dtype=np.float32)
            row_ids = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
        with torch.inference_mode():
            y_pred, _ = predict_profiles_um(model_b, X_val, variant_id, std_b, device=device)
        y_pred = np.asarray(y_pred, dtype=np.float64).reshape(-1)
        frames.append(
            pd.DataFrame(
                {
                    "run_id": spec["run_id"],
                    "parent_run_id": spec["parent_run_id"],
                    "original_failed_attempt_id": spec["original_attempt_id"],
                    "recovery_attempt_id": spec["attempt_id"],
                    "model_id": "HY03",
                    "pipeline_id": spec["pipeline_id"],
                    "role_id": "E06",
                    "protocol_id": "M08B1_5FOLD",
                    "fold_id": int(spec["fold_id"]),
                    "condition_id": cond,
                    "source_row_id": row_ids,
                    "y_pred_raw_um": y_pred,
                }
            )
        )

    # Verify Load B continuity (fingerprint unchanged after inference)
    fp_b_after = _compute_loaded_fingerprint(model_b, std_b, variant_id)
    if fp_b_after != fp_b:
        raise RuntimeError(f"Load B state mutated during inference: {fp_b_after} != {fp_b}")
    del model_b
    gc.collect()
    torch.cuda.empty_cache()

    out_df = pd.concat(frames, ignore_index=True)
    staged_path = attempt_dir / "staged_predictions.csv.gz"
    out_df.to_csv(staged_path, index=False, compression="gzip", float_format="%.17g")
    inf_sec = time.monotonic() - t_inf0

    (attempt_dir / "inference_summary.json").write_text(
        json.dumps(
            {
                "slot_id": spec["slot_id"],
                "n_conditions": len(spec["eval_matrices"]),
                "n_rows": int(len(out_df)),
                "inference_wall_sec": float(inf_sec),
                "load_b_fingerprint_before": fp_b,
                "load_b_fingerprint_after": fp_b_after,
                "load_b_continuity_verified": True,
                "peak_cuda_alloc_mb": float(torch.cuda.max_memory_allocated(0) / (1024 ** 2)),
                "peak_cuda_reserved_mb": float(torch.cuda.max_memory_reserved(0) / (1024 ** 2)),
                "staged_predictions_sha256": sha256_file(staged_path),
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
