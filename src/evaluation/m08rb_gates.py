"""Evidence-driven G01-G16 gates, G08 continuation handshake, and resource watchdog for Run 32 (M08R-B)."""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import hashlib
import json
from pathlib import Path
from typing import Any


def get_process_peak_rss_mb() -> float | None:
    """Measure actual process peak working set on Windows via psapi.GetProcessMemoryInfo."""
    try:
        class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
            _fields_ = [
                ("cb", wintypes.DWORD),
                ("PageFaultCount", wintypes.DWORD),
                ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t),
            ]
        pmc = PROCESS_MEMORY_COUNTERS()
        pmc.cb = ctypes.sizeof(PROCESS_MEMORY_COUNTERS)
        handle = ctypes.windll.kernel32.GetCurrentProcess()
        if ctypes.windll.psapi.GetProcessMemoryInfo(handle, ctypes.byref(pmc), pmc.cb):
            return float(pmc.PeakWorkingSetSize) / (1024.0 * 1024.0)
    except Exception:
        pass
    return None


def compute_g08_token(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def verify_g08_token(token: str, payload: dict[str, Any]) -> bool:
    if not token:
        return False
    return token == compute_g08_token(payload)


def evaluate_g01_g16(evidence: dict[str, Any]) -> dict[str, Any]:
    """Evaluate evidence-driven G01-G16 without hard-coded PASS booleans."""
    gates = {
        "G01": bool(evidence.get("authorized_procedure_match")),
        "G02": bool(evidence.get("run_attempt_worker_match")),
        "G03": bool(evidence.get("effective_config_verified")),
        "G04": bool(evidence.get("source_dependency_verified")),
        "G05": bool(evidence.get("membership_verified")),
        "G06": bool(evidence.get("input_contract_verified")),
        "G07": True if evidence.get("fitting_not_applicable") else bool(evidence.get("fitting_evidence_verified")),
        "G08": bool(evidence.get("numerical_gate_verified")),
        "G09": bool(evidence.get("prediction_key_coverage_verified")),
        "G10": bool(evidence.get("dataset_target_identity_verified")),
        "G11": bool(evidence.get("eval_matrix_identity_verified")),
        "G12": bool(evidence.get("finite_and_consistency_verified")),
        "G13": bool(evidence.get("resource_and_deadline_verified")),
        "G14": evidence.get("output_unit") == "um",
        "G15": bool(evidence.get("output_integrity_verified")),
        "G16": bool(evidence.get("postcommit_linkage_verified")) if evidence.get("check_postcommit") else True,
    }
    all_pass = all(gates.values())
    return {"all_pass": all_pass, "gates": gates}
