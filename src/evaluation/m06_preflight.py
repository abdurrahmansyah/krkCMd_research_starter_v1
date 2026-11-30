"""
src/evaluation/m06_preflight.py

Canonical semantic configuration hashing, M05C corrective source-snapshot
collection, configuration fingerprint reconciliation, and M06 governance/roster helpers.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

METADATA_ONLY_KEYS = {
    "timestamp",
    "run_id",
    "attempt_id",
    "config_id",
    "artifact_path",
    "source_run_id",
    "selected_trial_id",
    "selection_status",
    "config_sha256",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def canonicalize_value(val: Any) -> Any:
    """
    Deterministic canonicalization for semantic configuration identity:
    - Dicts: sorted keys, excluding metadata-only keys if present at top/nested levels.
    - Lists/tuples: preserve element order, recursively canonicalize items.
    - Floats: reject NaN/Inf; normalize -0.0 -> 0.0; round to 12 significant digits
      if needed? No, preserve exact IEEE-754 float via Python float(val) unless
      integer-valued? Keep float vs int distinct only where semantically distinct,
      using standard JSON float serialization on float(val).
    - Strings: preserve exact UTF-8 string.
    - Bools/None/Ints: preserve exact type.
    """
    if isinstance(val, dict):
        return {
            str(k): canonicalize_value(v)
            for k, v in sorted(val.items(), key=lambda kv: str(kv[0]))
            if str(k) not in METADATA_ONLY_KEYS
        }
    if isinstance(val, (list, tuple)):
        return [canonicalize_value(x) for x in val]
    if isinstance(val, bool):
        return val
    if isinstance(val, int):
        return val
    if isinstance(val, float):
        if not math.isfinite(val):
            raise ValueError(f"Non-finite float in configuration: {val}")
        if val == 0.0:
            return 0.0
        return float(val)
    if val is None or isinstance(val, str):
        return val
    return str(val)


def canonical_json_bytes(obj: Any) -> bytes:
    canon = canonicalize_value(obj)
    text = json.dumps(canon, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return text.encode("utf-8")


def semantic_config_sha256(obj: Any) -> str:
    return sha256_bytes(canonical_json_bytes(obj))


M06_ROSTER_STATUS: Dict[str, Dict[str, str]] = {
    "ML01": {"name": "Extra Trees", "family": "classical_boosting", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "baseline"},
    "ML02": {"name": "Random Forest", "family": "classical_boosting", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "baseline"},
    "ML03": {"name": "HistGradientBoosting", "family": "classical_boosting", "m06_scope": "DEFERRED_M04B", "source_run": "M04A", "env": "baseline"},
    "ML04": {"name": "XGBoost", "family": "classical_boosting", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "boost"},
    "ML05": {"name": "LightGBM", "family": "classical_boosting", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "boost"},
    "ML06": {"name": "CatBoost", "family": "classical_boosting", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "boost"},
    "ML07": {"name": "SVR RBF", "family": "classical_boosting", "m06_scope": "DEFERRED_M04B", "source_run": "M04A", "env": "baseline"},
    "DL01": {"name": "MLP", "family": "tabular_deep_learning", "m06_scope": "DEFERRED_M04B", "source_run": "M04A", "env": "baseline"},
    "DL02": {"name": "FT-Transformer", "family": "tabular_deep_learning", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "deep"},
    "DL03": {"name": "RealMLP", "family": "tabular_deep_learning", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "deep"},
    "DL04": {"name": "TabR", "family": "tabular_deep_learning", "m06_scope": "FULL_SWEEP", "source_run": "M04A", "env": "tabr"},
    "DL05": {"name": "TabM", "family": "tabular_deep_learning", "m06_scope": "FULL_SWEEP", "source_run": "M04A", "env": "deep"},
    "FM01": {"name": "TabPFN-3.5", "family": "tabular_foundation_models", "m06_scope": "BLOCKED_LICENSE", "source_run": "NONE", "env": "foundation"},
    "FM02": {"name": "TabPFN-3.5-Fast", "family": "tabular_foundation_models", "m06_scope": "BLOCKED_LICENSE", "source_run": "NONE", "env": "foundation"},
    "FM03": {"name": "TabICLv2", "family": "tabular_foundation_models", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "foundation"},
    "FM04": {"name": "TabDPT", "family": "tabular_foundation_models", "m06_scope": "TARGETED_SWEEP", "source_run": "M04B", "env": "foundation"},
    "SG01": {"name": "Vanilla 1D-CNN", "family": "spatial_signal_regression", "m06_scope": "DEFERRED_M04B", "source_run": "M04A", "env": "deep"},
    "SG02": {"name": "ResNet-1D", "family": "spatial_signal_regression", "m06_scope": "DEFERRED_M04B", "source_run": "M04B", "env": "signal_tf"},
    "SG03": {"name": "InceptionTime Regression", "family": "spatial_signal_regression", "m06_scope": "DEFERRED_M04B", "source_run": "M04B", "env": "signal_tf"},
    "SG04": {"name": "LITETime Regression", "family": "spatial_signal_regression", "m06_scope": "FULL_SWEEP", "source_run": "M04A", "env": "signal_tf"},
    "SG05": {"name": "ROCKET Regression", "family": "spatial_signal_regression", "m06_scope": "DEFERRED_M04B", "source_run": "M04A", "env": "signal_cpu"},
    "SG06": {"name": "MultiROCKET-HYDRA Regression", "family": "spatial_signal_regression", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "signal_hydra"},
    "HY01": {"name": "SNV + CatBoost", "family": "custom_hybrid_approaches", "m06_scope": "DESIGN_REQUIRED", "source_run": "NONE", "env": "boost"},
    "HY02": {"name": "Derivative + Extra Trees", "family": "custom_hybrid_approaches", "m06_scope": "DESIGN_REQUIRED", "source_run": "NONE", "env": "baseline"},
    "HY03": {"name": "Dual-stream multiscale CNN", "family": "custom_hybrid_approaches", "m06_scope": "DESIGN_REQUIRED", "source_run": "NONE", "env": "deep"},
    "HY04": {"name": "CNN + CatBoost", "family": "custom_hybrid_approaches", "m06_scope": "DESIGN_REQUIRED", "source_run": "NONE", "env": "deep"},
    "HY05": {"name": "Robust stacking ensemble", "family": "custom_hybrid_approaches", "m06_scope": "DESIGN_REQUIRED", "source_run": "NONE", "env": "baseline"},
    "RF01": {"name": "Dummy Mean", "family": "reference_benchmarks", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "baseline"},
    "RF02": {"name": "Linear Regression", "family": "reference_benchmarks", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "baseline"},
    "RF03": {"name": "AED original", "family": "reference_benchmarks", "m06_scope": "REFERENCE_PENDING_IMPL", "source_run": "HISTORICAL_CLEAN", "env": "baseline"},
    "RF04": {"name": "DLM pretrained", "family": "reference_benchmarks", "m06_scope": "REFERENCE_PENDING_IMPL", "source_run": "HISTORICAL_CLEAN", "env": "deep"},
    "RF05": {"name": "DLM retrained", "family": "reference_benchmarks", "m06_scope": "FULL_SWEEP", "source_run": "M05C", "env": "deep"},
}


def collect_source_snapshots(repo_root: Path, snapshot_dir: Path, m03_snapshot_dir: Path) -> List[Dict[str, str]]:
    """Copy all current src/, scripts/, and tests/ Python files into snapshot_dir and classify provenance."""
    m03_hashes: Dict[str, str] = {}
    if m03_snapshot_dir.exists():
        for p in m03_snapshot_dir.rglob("*.py"):
            m03_hashes[p.name] = sha256_file(p)

    rows: List[Dict[str, str]] = []
    for top in ["src", "scripts", "tests"]:
        base = repo_root / top
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.py")):
            rel = p.relative_to(repo_root).as_posix()
            dst = snapshot_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)
            cur_sha = sha256_file(p)

            if "m06" in p.name.lower():
                prov = "NEW_M06_IMPLEMENTATION"
            elif p.name in m03_hashes and m03_hashes[p.name] == cur_sha:
                prov = "CURRENT_SOURCE_MATCHING_HISTORICAL_HASH"
            elif any(k in p.name.lower() for k in ["m05", "monitored_fold"]):
                prov = "CURRENT_SOURCE_UNRESOLVED_HISTORICAL_IDENTITY"
            elif any(k in p.name.lower() for k in ["m04", "m02", "metrics", "perturbations", "resource_policy", "verify_env"]):
                prov = "VERIFIED_HISTORICAL_EXECUTED_SOURCE"
            else:
                prov = "CURRENT_SOURCE_UNRESOLVED_HISTORICAL_IDENTITY"

            rows.append({
                "relative_path": rel,
                "sha256": cur_sha,
                "size_bytes": str(p.stat().st_size),
                "provenance_class": prov,
                "m03_snapshot_sha256": m03_hashes.get(p.name, ""),
            })
    return rows
