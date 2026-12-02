"""Immutable researcher-derived authorization allowlist & reconciliation gate for M08A-C (D-023C, D-023G)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple


class AuthorizationError(RuntimeError):
    """Raised when an execution manifest or slot violates immutable D-023G authorization."""


def canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


# Exact researcher-approved Run 25 roster (D-023G)
RESEARCHER_APPROVED_M08AC_SPECS: List[Dict[str, Any]] = [
    {
        "approved_role": "E03",
        "model_id": "ML01",
        "pipeline_id": "ML01__RP05__AU03",
        "representation": "RP05",
        "n_features": 1002,
        "augmentation": "AU03",
        "env_name": ".venv",
        "backend": "cpu",
        "epochs": None,
        "folds": [0, 1, 2],
    },
    {
        "approved_role": "E04",
        "model_id": "ML01",
        "pipeline_id": "ML01__RP05__AU01",
        "representation": "RP05",
        "n_features": 1002,
        "augmentation": "AU01",
        "env_name": ".venv",
        "backend": "cpu",
        "epochs": None,
        "folds": [0, 1, 2],
    },
    {
        "approved_role": "E05",
        "model_id": "ML01",
        "pipeline_id": "ML01__RP05__AU02",
        "representation": "RP05",
        "n_features": 1002,
        "augmentation": "AU02",
        "env_name": ".venv",
        "backend": "cpu",
        "epochs": None,
        "folds": [0, 1, 2],
    },
    {
        "approved_role": "E09",
        "model_id": "DL03",
        "pipeline_id": "DL03__RP05__AU03",
        "representation": "RP05",
        "n_features": 1002,
        "augmentation": "AU03",
        "env_name": ".venv-deep",
        "backend": "cuda:0",
        "epochs": 140,
        "folds": [0, 1, 2],
    },
    {
        "approved_role": "E10",
        "model_id": "ML01",
        "pipeline_id": "ML01__RP02__AU04",
        "representation": "RP02",
        "n_features": 501,
        "augmentation": "AU04",
        "env_name": ".venv",
        "backend": "cpu",
        "epochs": None,
        "folds": [0, 1, 2],
    },
]


def build_immutable_allowlist(
    *,
    m05c_freeze_path: Path,
    rep_source_path: Path,
    aug_source_path: Path,
) -> Dict[str, Any]:
    m05c_cfg = json.loads(m05c_freeze_path.read_text(encoding="utf-8"))["selected_models"]
    rep_sha = sha256_file(rep_source_path)
    aug_sha = sha256_file(aug_source_path)

    pipelines: Dict[str, Dict[str, Any]] = {}
    slots: List[Dict[str, Any]] = []
    for base in RESEARCHER_APPROVED_M08AC_SPECS:
        mid = base["model_id"]
        cfg = dict(m05c_cfg[mid]["config"])
        spec = {
            **base,
            "config": cfg,
            "config_sha256": canonical_sha256(cfg),
            "rep_source_sha256": rep_sha,
            "aug_source_sha256": aug_sha,
        }
        spec["pipeline_fingerprint"] = canonical_sha256(spec)
        pipelines[spec["pipeline_id"]] = spec
        for f in spec["folds"]:
            slots.append({
                "pipeline_id": spec["pipeline_id"],
                "fold_id": int(f),
                "approved_role": spec["approved_role"],
                "pipeline_fingerprint": spec["pipeline_fingerprint"],
            })

    allowlist = {
        "authorization_basis": "D-021E_D-023G",
        "n_pipelines": len(pipelines),
        "n_slots": len(slots),
        "pipelines": pipelines,
        "slots": slots,
    }
    allowlist["allowlist_sha256"] = canonical_sha256(allowlist)
    return allowlist


def reconcile_execution_manifest(
    allowlist: Dict[str, Any],
    execution_manifest: Dict[str, Any],
) -> Dict[str, Any]:
    """Fail-closed reconciliation between immutable researcher allowlist and planned execution manifest."""
    errors: List[str] = []

    if execution_manifest.get("allowlist_sha256") != allowlist["allowlist_sha256"]:
        errors.append("allowlist_sha256 mismatch")

    exp_pipes = allowlist["pipelines"]
    planned_tasks = execution_manifest.get("tasks", [])
    if len(planned_tasks) != 15:
        errors.append(f"Expected exactly 15 slots, got {len(planned_tasks)}")

    seen_slots: set[Tuple[str, int]] = set()
    planned_pids: set[str] = set()

    for t in planned_tasks:
        pid = t.get("pipeline_id")
        fid = t.get("fold_id")
        if pid not in exp_pipes:
            errors.append(f"Unauthorized pipeline_id: {pid}")
            continue
        planned_pids.add(pid)
        if fid not in {0, 1, 2}:
            errors.append(f"Unauthorized fold_id {fid} for {pid}")
            continue
        key = (pid, int(fid))
        if key in seen_slots:
            errors.append(f"Duplicate slot {key}")
            continue
        seen_slots.add(key)

        exp = exp_pipes[pid]
        for fld in ["approved_role", "model_id", "representation", "augmentation", "env_name", "backend", "epochs", "config_sha256", "pipeline_fingerprint"]:
            if t.get(fld) != exp.get(fld):
                errors.append(f"Field mismatch for {key}.{fld}: got {t.get(fld)!r} != expected {exp.get(fld)!r}")

    missing_pids = set(exp_pipes.keys()) - planned_pids
    if missing_pids:
        errors.append(f"Missing approved pipelines: {sorted(missing_pids)}")

    if errors:
        raise AuthorizationError("Authorization reconciliation failed: " + "; ".join(errors))

    return {
        "reconciled": True,
        "n_pipelines": len(planned_pids),
        "n_slots": len(seen_slots),
        "allowlist_sha256": allowlist["allowlist_sha256"],
        "manifest_sha256": canonical_sha256(execution_manifest),
    }
