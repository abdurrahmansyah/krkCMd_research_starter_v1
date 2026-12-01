"""Fitted-state persistence and <= 1e-5 um reload parity for HY03 v1.1 (D-019E, D-019I)."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import torch

from src.evaluation.m07c_hy03_persistence import predict_profiles_um, sha256_file
from src.features.m07c_hy03_inputs import TargetStandardizer
from src.models.hy03_multiscale_cnn_v1_1 import (
    ARCHITECTURE_VERSION,
    build_hy03_v11_model,
    full_state_sha256,
    trainable_state_sha256,
)

RELOAD_TOLERANCE_UM = 1e-5


def save_hy03_v11_artifact(
    artifact_path: Path,
    model: torch.nn.Module,
    standardizer: TargetStandardizer,
    metadata: Dict[str, Any],
) -> str:
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "variant_id": metadata["variant_id"],
        "model_id": "HY03",
        "architecture_version": ARCHITECTURE_VERSION,
        "state_dict": {k: v.detach().cpu() for k, v in model.state_dict().items()},
        "target_standardizer": standardizer.to_dict(),
        "metadata": metadata,
    }
    torch.save(payload, artifact_path)
    return sha256_file(artifact_path)


def load_hy03_v11_artifact(
    artifact_path: Path,
    variant_id: str,
    device: torch.device,
) -> Tuple[torch.nn.Module, TargetStandardizer, Dict[str, Any]]:
    if device.type != "cuda":
        raise RuntimeError(f"BLOCKED_CUDA: Non-CUDA device rejected for reload: {device}")
    payload = torch.load(artifact_path, map_location="cpu", weights_only=False)
    if "state_dict" not in payload or "target_standardizer" not in payload:
        raise ValueError(f"Artifact {artifact_path} missing required state_dict or target_standardizer.")
    if payload.get("variant_id") != variant_id:
        raise ValueError(f"Variant mismatch: expected {variant_id}, got {payload.get('variant_id')}")
    if payload.get("architecture_version") != ARCHITECTURE_VERSION:
        raise ValueError(f"Architecture version mismatch: {payload.get('architecture_version')} != {ARCHITECTURE_VERSION}")

    model = build_hy03_v11_model(variant_id)
    model.load_state_dict(payload["state_dict"], strict=True)
    model.to(device)
    model.eval()
    standardizer = TargetStandardizer.from_dict(payload["target_standardizer"])
    return model, standardizer, payload.get("metadata", {})


def verify_v11_reload_parity(
    in_memory_model: torch.nn.Module,
    artifact_path: Path,
    variant_id: str,
    standardizer: TargetStandardizer,
    probe_X: np.ndarray,
    device: torch.device,
    batch_size: int = 128,
) -> Tuple[torch.nn.Module, TargetStandardizer, Dict[str, Any], np.ndarray, np.ndarray]:
    pred_mem, _ = predict_profiles_um(in_memory_model, probe_X, variant_id, standardizer, device, batch_size=batch_size)
    reloaded_model, reloaded_std, _ = load_hy03_v11_artifact(artifact_path, variant_id, device)
    pred_rel, _ = predict_profiles_um(reloaded_model, probe_X, variant_id, reloaded_std, device, batch_size=batch_size)

    max_diff = float(np.max(np.abs(pred_mem - pred_rel)))
    mem_full = full_state_sha256(in_memory_model)
    rel_full = full_state_sha256(reloaded_model)
    mem_trn = trainable_state_sha256(in_memory_model)
    rel_trn = trainable_state_sha256(reloaded_model)
    passed = (max_diff <= RELOAD_TOLERANCE_UM) and (mem_full == rel_full) and (mem_trn == rel_trn)
    report = {
        "variant_id": variant_id,
        "architecture_version": ARCHITECTURE_VERSION,
        "artifact_path": str(artifact_path),
        "artifact_sha256": sha256_file(artifact_path),
        "in_memory_full_sha256": mem_full,
        "reloaded_full_sha256": rel_full,
        "max_abs_diff_um": max_diff,
        "tolerance_um": RELOAD_TOLERANCE_UM,
        "reload_status": "PASS" if passed else "FAIL",
    }
    if not passed:
        raise RuntimeError(f"Reload parity gate FAILED for {variant_id}: max_diff={max_diff}, sha_match={mem_full==rel_full}")
    return reloaded_model, reloaded_std, report, pred_mem, pred_rel

