"""Run 19 (M07B-R): audit-only tests, after-integrity verification, and SHA256SUMS-verified review packages."""

from __future__ import annotations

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

from scripts.run_m07br_preflight import snapshot_envs, snapshot_protected_files

M07BR_DIR = sorted((ROOT / "reports" / "runs").glob("M07BR_*"))[-1]
FOR_REVIEW = ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def run_audit_only_tests() -> dict:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "tests/test_m07br_audit_only.py", "-v"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=120,
    )
    txt = (res.stdout or "") + "\n" + (res.stderr or "")
    (M07BR_DIR / "verification" / "M07BR_AUDIT_ONLY_TEST_RESULTS.txt").write_text(txt, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"Audit-only tests failed:\n{txt}")
    return {"returncode": res.returncode, "tail": txt.strip().splitlines()[-3:]}


def verify_after_integrity() -> dict:
    env_p = M07BR_DIR / "verification" / "M07BR_ENVIRONMENT_VERIFICATION.json"
    env_data = json.loads(env_p.read_text(encoding="utf-8"))
    envs_after = snapshot_envs()
    env_mismatches = [
        k for k, v in env_data["before"].items()
        if v.get("freeze_sha256") != envs_after.get(k, {}).get("freeze_sha256")
    ]
    env_data["after"] = envs_after
    env_data["after_captured_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
    env_data["mismatches"] = env_mismatches
    env_data["all_unchanged"] = len(env_mismatches) == 0
    env_p.write_text(json.dumps(env_data, indent=2), encoding="utf-8")

    int_p = M07BR_DIR / "verification" / "M07BR_BEFORE_AFTER_INTEGRITY.json"
    int_data = json.loads(int_p.read_text(encoding="utf-8"))
    files_after = snapshot_protected_files()
    file_mismatches = []
    for rel, binfo in int_data["before"].items():
        ainfo = files_after.get(rel, {})
        if binfo.get("status") != ainfo.get("status") or binfo.get("sha256") != ainfo.get("sha256"):
            file_mismatches.append(rel)
    int_data["after"] = files_after
    int_data["mismatches"] = file_mismatches
    int_data["all_unchanged"] = len(file_mismatches) == 0
    int_p.write_text(json.dumps(int_data, indent=2), encoding="utf-8")

    return {
        "envs_checked": len(envs_after),
        "envs_all_unchanged": env_data["all_unchanged"],
        "files_checked": len(files_after),
        "files_all_unchanged": int_data["all_unchanged"],
    }


def write_and_verify_zip(zip_path: Path, items: list[tuple[Path, str]]) -> dict:
    # Deduplicate arcnames cleanly
    seen = set()
    clean_items = []
    for fp, arc in items:
        if fp.is_file() and arc not in seen:
            seen.add(arc)
            clean_items.append((fp, arc))

    # Build SHA256SUMS.txt from exact file bytes
    manifest_lines = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp, arc in sorted(clean_items, key=lambda x: x[1]):
            data = fp.read_bytes()
            zf.writestr(arc, data)
            manifest_lines.append(f"{sha256_bytes(data).lower()}  {arc}")
        zf.writestr("SHA256SUMS.txt", ("\n".join(manifest_lines) + "\n").encode("utf-8"))

    # Independently reopen & verify every entry against SHA256SUMS.txt
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        assert len(names) == len(set(names)), "Duplicate archive entries detected!"
        sums_txt = zf.read("SHA256SUMS.txt").decode("utf-8").strip().splitlines()
        manifest_map = {}
        for ln in sums_txt:
            h, p = ln.split("  ", 1)
            manifest_map[p] = h.upper()
        non_manifest = [n for n in names if n != "SHA256SUMS.txt"]
        assert set(non_manifest) == set(manifest_map.keys()), "Manifest coverage mismatch!"
        byte_mismatches = []
        for n in non_manifest:
            if sha256_bytes(zf.read(n)) != manifest_map[n]:
                byte_mismatches.append(n)
        prohibited = [n for n in names if n.endswith((".npz", ".pkl", ".pt", ".ckpt", ".docx"))]
        assert not prohibited, f"Prohibited artifact in archive: {prohibited}"
        assert not byte_mismatches, f"Byte hash mismatches: {byte_mismatches}"

    ext_sha = sha256_file(zip_path)
    (zip_path.parent / f"{zip_path.name}.sha256").write_text(f"{ext_sha.lower()}  {zip_path.name}\n", encoding="utf-8")
    return {
        "archive": str(zip_path.relative_to(ROOT)),
        "size_bytes": zip_path.stat().st_size,
        "total_entries": len(names),
        "manifest_entries": len(manifest_map),
        "external_sha256": ext_sha,
        "byte_verified": True,
    }


def build_packages() -> dict:
    # 1. M07BR_corrective_review_package.zip
    corr_items: list[tuple[Path, str]] = []
    for sub in [
        "governance", "preflight", "historical_evidence", "historical_corrections",
        "source_snapshots", "source_dependency_audit", "configuration_audit",
        "augmentation_audit", "membership_audit", "evaluation_identity_audit",
        "baseline_audit", "artifact_audit", "execution_audit", "resource_audit",
        "numerical_verification", "corrective_documents", "verification",
    ]:
        d = M07BR_DIR / sub
        if d.is_dir():
            for fp in sorted(d.rglob("*")):
                if fp.is_file():
                    corr_items.append((fp, f"M07BR/{fp.relative_to(M07BR_DIR).as_posix()}"))

    # Include M07B-R audit scripts & test + key historical M07A/M07B source files
    for rel in [
        "docs/DECISIONS.md",
        "docs/EXPERIMENT_LOG.md",
        "scripts/run_m07br_preflight.py",
        "scripts/run_m07br_audit_part1.py",
        "scripts/run_m07br_audit_part2.py",
        "scripts/run_m07br_audit_part3.py",
        "scripts/run_m07br_audit_part4.py",
        "scripts/run_m07br_hy03_design.py",
        "scripts/run_m07br_package_and_verify.py",
        "tests/test_m07br_audit_only.py",
        "src/features/m07a_representations.py",
        "src/features/m07b_augmentation.py",
        "src/evaluation/m07a_worker.py",
        "src/evaluation/m07b_worker.py",
        "src/evaluation/m06_data_and_perturbations.py",
        "src/evaluation/m06_preflight.py",
        "src/evaluation/metrics.py",
        "scripts/resource_policy.py",
        "scripts/run_m07a_score_and_pareto.py",
        "scripts/run_m07b_prepare_and_gates.py",
        "scripts/run_m07b_experiment.py",
        "scripts/run_m07b_score_and_pareto.py",
    ]:
        corr_items.append((ROOT / rel, f"source/{rel}"))

    res_corr = write_and_verify_zip(FOR_REVIEW / "M07BR_corrective_review_package.zip", corr_items)

    # 2. M07C_HY03_design_review_package.zip (design-only)
    design_items: list[tuple[Path, str]] = []
    for sub in ["m07c_design", "m07d_planning", "figures"]:
        d = M07BR_DIR / sub
        if d.is_dir():
            for fp in sorted(d.rglob("*")):
                if fp.is_file():
                    design_items.append((fp, f"M07C_design/{fp.relative_to(M07BR_DIR).as_posix()}"))
    res_design = write_and_verify_zip(FOR_REVIEW / "M07C_HY03_design_review_package.zip", design_items)

    archive_verif = {"corrective_review_package": res_corr, "hy03_design_review_package": res_design}
    (M07BR_DIR / "verification" / "M07BR_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps(archive_verif, indent=2), encoding="utf-8"
    )
    return archive_verif


def main() -> None:
    ut = run_audit_only_tests()
    integ = verify_after_integrity()
    pkgs = build_packages()
    print(json.dumps({"audit_tests": ut, "integrity": integ, "archives": pkgs}, indent=2))


if __name__ == "__main__":
    main()
