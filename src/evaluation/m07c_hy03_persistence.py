"""Fitted-state persistence and <= 1e-5 um reload-parity gate for HY03 (D-018I)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import torch

from src.features.m07c_hy03_inputs import TargetStandardizer, prepare_hy03_inputs
from src.models.hy03_multiscale_cnn import build_hy03_model, model_state_sha256

RELOAD_TOLERANCE_UM = 1e-5


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def predict_profiles_um(
    model: torch.nn.Module,
    X_profiles: np.ndarray,
    variant_id: str,
    standardizer: TargetStandardizer,
    device: torch.device,
    batch_size: int = 128,
    collect_gate: bool = False,
) -> Tuple[np.ndarray, Dict[str, Any] | None]:
    """Run deterministic inference in eval mode without gradient tracking."""
    model.eval()
    tensors = [torch.from_numpy(arr) for arr in prepare_hy03_inputs(X_profiles, variant_id)]
    n = len(X_profiles)
    preds_std = []
    gate_vals = []
    with torch.no_grad():
        for start in range(0, n, batch_size):
            end = min(start + batch_size, n)
            batch = [t[start:end].to(device, dtype=torch.float32) for t in tensors]
            if collect_gate and hasattr(model, "forward_with_gate"):
                out, g = model.forward_with_gate(*batch)
                gate_vals.append(g.detach().cpu().numpy())
            else:
                out = model(*batch)
            preds_std.append(out.detach().cpu().numpy().reshape(-1))
    y_std = np.concatenate(preds_std, axis=0)
    y_um = standardizer.inverse_transform(y_std)
    gate_summary = None
    if gate_vals:
        g_all = np.concatenate(gate_vals, axis=0)
        gate_summary = {
            "mean": float(np.mean(g_all)),
            "std": float(np.std(g_all)),
            "q10": float(np.quantile(g_all, 0.10)),
            "q50": float(np.quantile(g_all, 0.50)),
            "q90": float(np.quantile(g_all, 0.90)),
            "frac_lt_005": float(np.mean(g_all < 0.05)),
            "frac_gt_095": float(np.mean(g_all > 0.95)),
        }
    return y_um, gate_summary


def save_hy03_artifact(
    artifact_path: Path,
    model: torch.nn.Module,
    standardizer: TargetStandardizer,
    metadata: Dict[str, Any],
) -> str:
    """Persist actual state_dict, target stats, and provenance metadata."""
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "variant_id": metadata["variant_id"],
        "model_id": "HY03",
        "state_dict": {k: v.detach().cpu() for k, v in model.state_dict().items()},
        "target_standardizer": standardizer.to_dict(),
        "metadata": metadata,
    }
    torch.save(payload, artifact_path)
    return sha256_file(artifact_path)


def load_hy03_artifact(
    artifact_path: Path,
    variant_id: str,
    device: torch.device,
) -> Tuple[torch.nn.Module, TargetStandardizer, Dict[str, Any]]:
    """Reload fitted HY03 state_dict strictly into a fresh matching architecture."""
    payload = torch.load(artifact_path, map_location="cpu", weights_only=False)
    if "state_dict" not in payload or "target_standardizer" not in payload:
        raise ValueError(f"Artifact {artifact_path} missing required state_dict or target_standardizer.")
    if payload.get("variant_id") != variant_id:
        raise ValueError(f"Variant mismatch: expected {variant_id}, got {payload.get('variant_id')}")
    model = build_hy03_model(variant_id)
    model.load_state_dict(payload["state_dict"], strict=True)
    model.to(device)
    model.eval()
    standardizer = TargetStandardizer.from_dict(payload["target_standardizer"])
    return model, standardizer, payload.get("metadata", {})


def verify_reload_parity(
    in_memory_model: torch.nn.Module,
    artifact_path: Path,
    variant_id: str,
    standardizer: TargetStandardizer,
    probe_X: np.ndarray,
    device: torch.device,
    batch_size: int = 128,
) -> Tuple[torch.nn.Module, TargetStandardizer, Dict[str, Any]]:
    """Verify <= 1e-5 um reload parity and return the reloaded model for scientific inference."""
    pred_mem, _ = predict_profiles_um(in_memory_model, probe_X, variant_id, standardizer, device, batch_size=batch_size)
    reloaded_model, reloaded_std, _ = load_hy03_artifact(artifact_path, variant_id, device)
    pred_rel, _ = predict_profiles_um(reloaded_model, probe_X, variant_id, reloaded_std, device, batch_size=batch_size)

    max_diff = float(np.max(np.abs(pred_mem - pred_rel)))
    mem_sha = model_state_sha256(in_memory_model)
    rel_sha = model_state_sha256(reloaded_model)
    passed = (max_diff <= RELOAD_TOLERANCE_UM) and (mem_sha == rel_sha)
    report = {
        "variant_id": variant_id,
        "artifact_path": str(artifact_path),
        "artifact_sha256": sha256_file(artifact_path),
        "in_memory_state_sha256": mem_sha,
        "reloaded_state_sha256": rel_sha,
        "max_abs_diff_um": max_diff,
        "tolerance_um": RELOAD_TOLERANCE_UM,
        "reload_status": "PASS" if passed else "FAIL",
        "probe_mem_sample": pred_mem[:10].tolist(),
        "probe_rel_sample": pred_rel[:10].tolist(),
    }
    if not passed:
        raise RuntimeError(f"Reload parity gate FAILED for {variant_id}: max_diff={max_diff}, sha_match={mem_sha==rel_sha}")
    return reloaded_model, reloaded_std, report
