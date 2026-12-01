"""Run 20 (M07C) Blocked Closure: Ledger, Reports, Unit Tests, Integrity, Dependency Closure, and Review Package."""

from __future__ import annotations

import ast
import datetime as dt
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd

from scripts.run_m07c_preflight import snapshot_envs, snapshot_protected_files

M07C_DIR = sorted((ROOT / "reports" / "runs").glob("M07C_*"))[-1]
FOR_REVIEW = ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def write_blocked_execution_and_reports() -> None:
    # Execution ledgers recording 0 scientific attempts consumed
    ex_dir = M07C_DIR / "execution"
    ex_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for k in [0, 1, 2]:
        for vid in ["HY03-V01", "HY03-V02", "HY03-V03", "HY03-V04", "HY03-V05", "HY03-V06"]:
            rows.append({
                "run_id": M07C_DIR.name, "variant_id": vid, "model_id": "HY03",
                "fold_id": k, "attempt_id": "NONE",
                "scientific_attempt_consumed": False,
                "acceptance_status": "BLOCKED_DETERMINISM",
                "failure_reason": "adaptive_avg_pool2d_backward_cuda has no deterministic CUDA implementation under torch.use_deterministic_algorithms(True)",
            })
    pd.DataFrame(rows).to_csv(ex_dir / "M07C_SCIENTIFIC_ATTEMPT_LEDGER.csv", index=False)
    pd.DataFrame([{
        "max_attempts": 18, "consumed_attempts": 0,
        "max_cumulative_sec": 32400.0, "used_cumulative_sec": 0.0,
        "status": "BLOCKED_AT_SYNTHETIC_READINESS",
    }]).to_csv(ex_dir / "M07C_SCIENTIFIC_BUDGET_LEDGER.csv", index=False)
    pd.DataFrame([
        {"variant_id": f"HY03-V0{i}", "completed_folds": 0, "completed_evals": 0, "status": "BLOCKED_DETERMINISM"}
        for i in range(1, 7)
    ]).to_csv(ex_dir / "M07C_VARIANT_COMPLETENESS.csv", index=False)
    pd.DataFrame(rows).to_csv(ex_dir / "M07C_SCIENTIFIC_FAILURES.csv", index=False)

    # Reports
    rep_dir = M07C_DIR / "reports"
    rep_dir.mkdir(parents=True, exist_ok=True)
    (rep_dir / "M07C_HY03_SCIENTIFIC_REPORT.md").write_text(
        f"""# M07C HY03 Scientific Report — BLOCKED at Stage E (Synthetic Determinism Gate)

- **Run ID:** `{M07C_DIR.name}`
- **Phase Status:** `BLOCKED` (`0 / 18` scientific fitting procedures executed; `0` predictions generated)
- **Root Cause:** Under `D-018E` (CUDA FP32) and `D-018F` (`torch.use_deterministic_algorithms(True, warn_only=False)`), `HY03CommonBranch` (`AdaptiveAvgPool1d(8)`) raises `RuntimeError: adaptive_avg_pool2d_backward_cuda does not have a deterministic implementation` during backward pass in `.venv-deep`.
- **Policy Compliance (Section 25):** Strict determinism was NOT weakened, `AdaptiveAvgPool1d` was NOT substituted, and CPU fallback was NOT used.
""",
        encoding="utf-8",
    )
    (rep_dir / "M07C_UNRESOLVED_VARIANTS.md").write_text(
        "# M07C Unresolved Variants\n\nAll 6 variants (`HY03-V01` through `HY03-V06`) are `BLOCKED_DETERMINISM` because all 6 use `HY03CommonBranch` (`AdaptiveAvgPool1d(8)`).\n",
        encoding="utf-8",
    )
    m07d_dir = M07C_DIR / "m07d_planning"
    m07d_dir.mkdir(parents=True, exist_ok=True)
    (m07d_dir / "M07D_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        """# Researcher Decision Required to Unblock M07C

M07C stopped at Stage E (`BLOCKED_DETERMINISM`) per Section 25. To proceed, explicit researcher approval is needed for ONE of:
1. **Option A (Recommended):** Replace `AdaptiveAvgPool1d(8)` with deterministic fixed `AvgPool1d` (e.g. `AvgPool1d(kernel_size=31, stride=31)` on length `250` -> `8` bins) while keeping `torch.use_deterministic_algorithms(True, warn_only=False)` on CUDA.
2. **Option B:** Keep `AdaptiveAvgPool1d(8)` and approve `torch.use_deterministic_algorithms(True, warn_only=True)` for that CUDA op.
""",
        encoding="utf-8",
    )


def run_unit_tests() -> dict:
    py_deep = ROOT / ".venv-deep" / "Scripts" / "python.exe"
    res = subprocess.run(
        [str(py_deep), "-m", "unittest", "tests/test_m07c_hy03_governance_and_architecture.py", "-v"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    txt = (res.stdout or "") + "\n" + (res.stderr or "")
    (M07C_DIR / "verification" / "M07C_UNIT_TEST_RESULTS.txt").write_text(txt, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"M07C unit tests failed:\n{txt}")
    return {"returncode": res.returncode, "tail": txt.strip().splitlines()[-3:]}


def verify_integrity_and_sources() -> dict:
    env_p = M07C_DIR / "verification" / "M07C_ENVIRONMENT_VERIFICATION.json"
    env_data = json.loads(env_p.read_text(encoding="utf-8"))
    envs_after = snapshot_envs()
    env_mismatches = [k for k, v in env_data["before"].items() if v.get("freeze_sha256") != envs_after.get(k, {}).get("freeze_sha256")]
    env_data["after"] = envs_after
    env_data["mismatches"] = env_mismatches
    env_data["all_unchanged"] = len(env_mismatches) == 0
    env_p.write_text(json.dumps(env_data, indent=2), encoding="utf-8")

    int_p = M07C_DIR / "verification" / "M07C_BEFORE_AFTER_INTEGRITY.json"
    int_data = json.loads(int_p.read_text(encoding="utf-8"))
    files_after = snapshot_protected_files()
    file_mismatches = [
        rel for rel, binfo in int_data["before"].items()
        if binfo.get("status") != files_after.get(rel, {}).get("status") or binfo.get("sha256") != files_after.get(rel, {}).get("sha256")
    ]
    int_data["after"] = files_after
    int_data["mismatches"] = file_mismatches
    int_data["all_unchanged"] = len(file_mismatches) == 0
    int_p.write_text(json.dumps(int_data, indent=2), encoding="utf-8")

    # Static dependency closure
    entry_points = [
        "scripts/run_m07c_preflight.py",
        "scripts/run_m07c_synthetic_readiness.py",
        "scripts/run_m07c_close_blocked.py",
        "src/models/hy03_multiscale_cnn.py",
        "src/features/m07c_hy03_inputs.py",
        "src/evaluation/m07c_hy03_persistence.py",
        "src/evaluation/m07c_hy03_training.py",
        "tests/test_m07c_hy03_governance_and_architecture.py",
    ]
    visited = set()
    queue = [(ep, ep, "entry_point") for ep in entry_points if (ROOT / ep).is_file()]
    dep_rows = []
    while queue:
        parent, rel, dtype = queue.pop(0)
        if (parent, rel) in visited:
            continue
        visited.add((parent, rel))
        fp = ROOT / rel
        dep_rows.append({
            "parent_entry_point": parent,
            "repository_relative_path": rel,
            "dependency_type": dtype,
            "sha256": sha256_file(fp) if fp.is_file() else None,
            "present": fp.is_file(),
        })
        if fp.is_file():
            tree = ast.parse(fp.read_text(encoding="utf-8"), filename=str(fp))
            for node in ast.walk(tree):
                mod = getattr(node, "module", None) if isinstance(node, ast.ImportFrom) else None
                if mod and mod.startswith(("src.", "scripts.")):
                    cand = mod.replace(".", "/") + ".py"
                    if (ROOT / cand).is_file():
                        queue.append((rel, cand, "static_import"))

    dep_df = pd.DataFrame(dep_rows)
    dep_df.to_csv(M07C_DIR / "verification" / "M07C_EXECUTION_SOURCE_DEPENDENCY_REGISTER.csv", index=False)
    unique_sources = sorted(dep_df["repository_relative_path"].unique().tolist())
    pd.DataFrame([{"relpath": s, "sha256": sha256_file(ROOT / s)} for s in unique_sources]).to_csv(
        M07C_DIR / "source_snapshots" / "M07C_SOURCE_SNAPSHOT_INVENTORY.csv", index=False
    )
    return {
        "envs_all_unchanged": env_data["all_unchanged"],
        "files_all_unchanged": int_data["all_unchanged"],
        "unique_sources": unique_sources,
    }


def package_review_zip(unique_sources: list[str]) -> dict:
    zip_path = FOR_REVIEW / "M07C_review_package.zip"
    items: list[tuple[Path, str]] = []
    for sub in [
        "governance", "preflight", "historical_corrections", "source_snapshots",
        "architecture", "configurations", "synthetic_tests", "synthetic_profiling",
        "splits", "augmentation_references", "evaluation_references",
        "inherited_baselines", "execution", "reports", "verification", "m07d_planning",
    ]:
        d = M07C_DIR / sub
        if d.is_dir():
            for fp in sorted(d.rglob("*")):
                if fp.is_file() and not fp.name.endswith(".pt"):
                    items.append((fp, f"M07C/{fp.relative_to(M07C_DIR).as_posix()}"))
    for rel in unique_sources + ["docs/DECISIONS.md", "docs/EXPERIMENT_LOG.md"]:
        fp = ROOT / rel
        if fp.is_file():
            items.append((fp, f"source/{rel}"))

    seen = set()
    clean_items = []
    for fp, arc in sorted(items, key=lambda x: x[1]):
        if arc not in seen:
            seen.add(arc)
            clean_items.append((fp, arc))

    manifest_lines = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp, arc in clean_items:
            data = fp.read_bytes()
            zf.writestr(arc, data)
            manifest_lines.append(f"{sha256_bytes(data).lower()}  {arc}")
        zf.writestr("SHA256SUMS.txt", ("\n".join(manifest_lines) + "\n").encode("utf-8"))

    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        sums = dict(ln.split("  ", 1)[::-1] for ln in zf.read("SHA256SUMS.txt").decode("utf-8").strip().splitlines())
        non_man = [n for n in names if n != "SHA256SUMS.txt"]
        assert set(non_man) == set(sums.keys())
        assert all(sha256_bytes(zf.read(n)).lower() == sums[n] for n in non_man)
        assert not any(n.endswith((".npz", ".pkl", ".pt", ".ckpt", ".docx")) for n in names)

    ext_sha = sha256_file(zip_path)
    (FOR_REVIEW / "M07C_review_package.zip.sha256").write_text(f"{ext_sha.lower()}  M07C_review_package.zip\n", encoding="utf-8")
    cov = {
        "archive": str(zip_path.relative_to(ROOT)),
        "size_bytes": zip_path.stat().st_size,
        "total_entries": len(names),
        "manifest_entries": len(sums),
        "external_sha256": ext_sha,
        "sources_covered": len(unique_sources),
        "byte_verified": True,
    }
    (M07C_DIR / "verification" / "M07C_ARCHIVE_SOURCE_COVERAGE_VERIFICATION.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (M07C_DIR / "verification" / "M07C_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    return cov


def main() -> None:
    write_blocked_execution_and_reports()
    ut = run_unit_tests()
    integ = verify_integrity_and_sources()
    pkg = package_review_zip(integ["unique_sources"])
    print(json.dumps({"unit_tests": ut, "envs_all_unchanged": integ["envs_all_unchanged"], "files_all_unchanged": integ["files_all_unchanged"], "archive": pkg}, indent=2))


if __name__ == "__main__":
    main()
