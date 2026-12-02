"""Artifact & state provenance helpers for M08A."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List
import hashlib
import pandas as pd


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_hy03_inventory(pt_path: Path, *, pipeline_id: str, fold_id: int) -> List[Dict[str, Any]]:
    import torch

    ckpt = torch.load(pt_path, map_location="cpu", weights_only=False)
    sd = ckpt["state_dict"]
    rows = []
    for k, t in sd.items():
        arr = t.detach().cpu().numpy()
        rows.append({
            "pipeline_id": pipeline_id,
            "fold_id": fold_id,
            "tensor_name": k,
            "shape": str(list(arr.shape)),
            "dtype": str(arr.dtype),
            "is_buffer": bool("running_" in k or "num_batches_tracked" in k),
            "mean": float(arr.mean()) if arr.size > 0 else 0.0,
            "std": float(arr.std()) if arr.size > 0 else 0.0,
        })
    return rows
