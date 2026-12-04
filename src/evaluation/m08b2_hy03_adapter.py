"""M08B2 Versioned HY03 Adapter: Strict TargetStandardizer (mu_train/sd_train) & Loader Verification."""

from __future__ import annotations

import hashlib
import inspect
import json
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np


class HY03ContractError(ValueError):
    """Raised on TargetStandardizer schema, loader signature, or fitted-state violation."""


def validate_target_standardizer_schema(
    std_dict: Dict[str, Any],
    *,
    expected_mu_train: Optional[float] = None,
    expected_std_train: Optional[float] = None,
    tol: float = 1e-9,
) -> Dict[str, float]:
    """Strictly validate canonical TargetStandardizer schema (mu_train, std_train, scale_train; zero permissive fallback)."""
    if not isinstance(std_dict, dict):
        raise HY03ContractError("TargetStandardizer must be a dict")
    for req_key in ("mu_train", "std_train", "scale_train"):
        if req_key not in std_dict:
            raise HY03ContractError(f"Missing required TargetStandardizer key '{req_key}' (keys={sorted(std_dict.keys())})")
        val = std_dict[req_key]
        if isinstance(val, bool) or not isinstance(val, (int, float, np.floating)):
            raise HY03ContractError(f"Invalid type for '{req_key}': {type(val)}")
        if not np.isfinite(float(val)):
            raise HY03ContractError(f"Non-finite '{req_key}': {val}")

    mu = float(std_dict["mu_train"])
    sd = float(std_dict["std_train"])
    sc = float(std_dict["scale_train"])
    if sc < 1e-8 or sd < 0.0:
        raise HY03ContractError(f"Invalid TargetStandardizer scale std_train={sd}, scale_train={sc}")

    if expected_mu_train is not None and abs(mu - float(expected_mu_train)) > tol:
        raise HY03ContractError(f"mu_train mismatch: {mu} != {expected_mu_train}")
    if expected_std_train is not None and abs(sd - float(expected_std_train)) > tol:
        raise HY03ContractError(f"std_train mismatch: {sd} != {expected_std_train}")
    return {"mu_train": mu, "std_train": sd, "scale_train": sc}


def verify_loaded_hy03_state(
    model: Any,
    standardizer: Any,
    *,
    variant_id: str,
    expected_mu_train: Optional[float] = None,
    expected_std_train: Optional[float] = None,
) -> Dict[str, Any]:
    """Verify loaded HY03 v1.1 model params (63,169), 250x8 pooling buffer, TargetStandardizer & fingerprint."""
    trainable_params = int(sum(p.numel() for p in model.parameters() if p.requires_grad))
    if trainable_params != 63169:
        raise HY03ContractError(f"Expected 63169 trainable params, got {trainable_params}")

    pool_buf = None
    for _name, buf in model.named_buffers():
        if tuple(buf.shape) == (250, 8):
            pool_buf = buf.detach().cpu().numpy()
            break
    if pool_buf is None:
        raise HY03ContractError("Missing 250x8 deterministic pooling buffer")
    nz = int(np.sum(pool_buf != 0.0))
    if nz != 256 or not np.allclose(pool_buf[pool_buf != 0.0], 1.0 / 32.0, atol=1e-7):
        raise HY03ContractError(f"Pooling buffer numerical mismatch: nz={nz}")

    std_dict = standardizer.to_dict()
    validated_std = validate_target_standardizer_schema(
        std_dict, expected_mu_train=expected_mu_train, expected_std_train=expected_std_train
    )
    if hasattr(type(standardizer), "from_dict"):
        rt = type(standardizer).from_dict(std_dict).to_dict()
        if abs(float(rt["mu_train"]) - validated_std["mu_train"]) > 1e-12 or abs(float(rt["std_train"]) - validated_std["std_train"]) > 1e-12:
            raise HY03ContractError("TargetStandardizer roundtrip mismatch")

    h = hashlib.sha256()
    h.update(variant_id.encode("utf-8"))
    for k in sorted(model.state_dict().keys()):
        t = model.state_dict()[k].detach().cpu().contiguous()
        h.update(k.encode("utf-8"))
        h.update(str(tuple(t.shape)).encode("utf-8"))
        h.update(str(t.dtype).encode("utf-8"))
        h.update(t.numpy().tobytes())
    h.update(json.dumps(validated_std, sort_keys=True).encode("utf-8"))

    return {
        "trainable_params": trainable_params,
        "pooling_buffer_verified": True,
        "standardizer_verified": True,
        "mu_train": validated_std["mu_train"],
        "std_train": validated_std["std_train"],
        "scale_train": validated_std["scale_train"],
        "loaded_state_fingerprint": h.hexdigest(),
    }


def load_and_verify_hy03(
    artifact_path: Path,
    *,
    variant_id: str,
    device: Any,
    expected_mu_train: Optional[float] = None,
    expected_std_train: Optional[float] = None,
):
    from src.evaluation.m07c_hy03_persistence_v1_1 import load_hy03_v11_artifact

    sig = inspect.signature(load_hy03_v11_artifact)
    if "variant_id" not in sig.parameters:
        raise HY03ContractError(f"Incompatible loader signature: {sig}")
    model, std, meta = load_hy03_v11_artifact(artifact_path, variant_id=variant_id, device=device)
    model.eval()
    info = verify_loaded_hy03_state(
        model, std, variant_id=variant_id, expected_mu_train=expected_mu_train, expected_std_train=expected_std_train
    )
    return model, std, meta, info
