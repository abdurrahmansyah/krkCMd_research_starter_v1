"""M09 Stage O: Environment Verification, Protected-File Audit, and 6-ZIP Packaging.

Creates:
  - RUN_DIR/historical_closure/M09_FINAL_ENVIRONMENT_READINESS_AFTER.json
  - RUN_DIR/historical_closure/M09_PROTECTED_FILE_AFTER_VERIFICATION.csv
  - for_review/M09_bilingual_manuscript_package.zip
  - for_review/M09_publication_assets.zip
  - for_review/M09_literature_and_claim_verification.zip
  - for_review/M09_consolidated_reproducibility_package.zip
  - for_review/M09_supplementary_scientific_evidence.zip
  - for_review/M09_review_package.zip
  - for_review/M09_ARCHIVE_INTEGRITY_VERIFICATION.json
  - for_review/M09_SHA256SUMS.txt
"""
from __future__ import annotations

import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
from scripts.run_m08a_preflight import capture_env_snapshot
RUN_DIR = REPO_ROOT / (REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").read_text(encoding="utf-8").strip()
FOR_REVIEW = REPO_ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_environments() -> dict[str, Any]:
    before_path = RUN_DIR / "historical_closure" / "M09_FINAL_ENVIRONMENT_VERIFICATION.json"
    before_obj = json.loads(before_path.read_text(encoding="utf-8"))
    before_list = before_obj.get("environments", [])
    after_list: list[dict[str, Any]] = []
    diffs: list[dict[str, Any]] = []
    for binfo in before_list:
        venv_name = binfo["venv"]
        after_entry = capture_env_snapshot(venv_name)
        after_list.append(after_entry)
        if (
            binfo.get("pip_freeze_sha256") != after_entry.get("pip_freeze_sha256")
            or binfo.get("package_count") != after_entry.get("package_count")
            or binfo.get("pyvenv_cfg_sha256") != after_entry.get("pyvenv_cfg_sha256")
        ):
            diffs.append({"venv": venv_name, "before": binfo, "after": after_entry})

    after_path = RUN_DIR / "historical_closure" / "M09_FINAL_ENVIRONMENT_READINESS_AFTER.json"
    after_path.write_text(json.dumps({"run_id": RUN_DIR.name, "phase": "after", "environments": after_list}, indent=2), encoding="utf-8")
    return {"n_venvs": len(after_list), "n_diffs": len(diffs), "diffs": diffs, "unchanged": len(diffs) == 0}


def verify_protected_files() -> dict[str, Any]:
    reg_path = RUN_DIR / "historical_closure" / "M09_PROTECTED_FILE_REGISTER.csv"
    df = pd.read_csv(reg_path)
    rows = []
    n_changed = 0
    for _, r in df.iterrows():
        p = Path(r["path"])
        exists_now = p.exists()
        sha_now = sha256_file(p) if exists_now else None
        match = (bool(r["exists"]) == exists_now) and (str(r["sha256"]) == str(sha_now))
        if not match:
            n_changed += 1
        rows.append({
            "path": str(p),
            "expected_sha256": r["sha256"],
            "actual_sha256": sha_now,
            "unchanged": match,
        })
    out_df = pd.DataFrame(rows)
    out_df.to_csv(RUN_DIR / "historical_closure" / "M09_PROTECTED_FILE_AFTER_VERIFICATION.csv", index=False)
    return {"n_protected": len(out_df), "n_changed": n_changed, "all_unchanged": n_changed == 0}


def _collect_files(paths: list[Path]) -> list[Path]:
    collected: list[Path] = []
    seen: set[Path] = set()
    for p in paths:
        if not p.exists():
            continue
        if p.is_file():
            rp = p.resolve()
            if rp not in seen:
                seen.add(rp)
                collected.append(p)
        elif p.is_dir():
            for fp in sorted(p.rglob("*")):
                if fp.is_file():
                    rp = fp.resolve()
                    if rp not in seen:
                        seen.add(rp)
                        collected.append(fp)
    return collected


def build_and_verify_zip(zip_path: Path, source_paths: list[Path]) -> dict[str, Any]:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    files = _collect_files(source_paths)
    manifest_rows = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp in files:
            arcname = fp.relative_to(REPO_ROOT).as_posix()
            data = fp.read_bytes()
            zf.writestr(arcname, data)
            manifest_rows.append({
                "archive_path": arcname,
                "size_bytes": len(data),
                "sha256": sha256_bytes(data),
            })
        manifest_csv = pd.DataFrame(manifest_rows).to_csv(index=False).encode("utf-8")
        zf.writestr("INTERNAL_SHA256_MANIFEST.csv", manifest_csv)

    # Independent read-back verification
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        assert bad is None, f"CRC error in {zip_path.name}: {bad}"
        man = pd.read_csv(io.BytesIO(zf.read("INTERNAL_SHA256_MANIFEST.csv")))
        for _, mr in man.iterrows():
            raw = zf.read(mr["archive_path"])
            assert len(raw) == int(mr["size_bytes"]), f"Size mismatch for {mr['archive_path']}"
            assert sha256_bytes(raw) == mr["sha256"], f"SHA256 mismatch for {mr['archive_path']}"

    return {
        "zip_name": zip_path.name,
        "zip_size_bytes": zip_path.stat().st_size,
        "zip_sha256": sha256_file(zip_path),
        "n_archived_files": len(manifest_rows),
        "crc_ok": True,
        "internal_manifest_verified": True,
    }


def main() -> None:
    FOR_REVIEW.mkdir(parents=True, exist_ok=True)
    env_res = verify_environments()
    prot_res = verify_protected_files()

    packages = {
        "M09_bilingual_manuscript_package.zip": [
            REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_en_v1.0.docx",
            REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_id_v1.0.docx",
            REPO_ROOT / "manuscript" / "final" / "supplementary" / "M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md",
            REPO_ROOT / "manuscript" / "final" / "supplementary" / "M09_BILINGUAL_CONSISTENCY_REPORT.md",
            REPO_ROOT / "manuscript" / "final" / "document_qa" / "M09_DOCUMENT_QA_REPORT.md",
        ],
        "M09_publication_assets.zip": [
            REPO_ROOT / "manuscript" / "final" / "tables",
            REPO_ROOT / "manuscript" / "final" / "figures",
            REPO_ROOT / "manuscript" / "final" / "M09_PUBLICATION_ASSET_REGISTER.csv",
        ],
        "M09_literature_and_claim_verification.zip": [
            REPO_ROOT / "manuscript" / "final" / "references",
            RUN_DIR / "literature",
            RUN_DIR / "claim_validation",
        ],
        "M09_consolidated_reproducibility_package.zip": [
            REPO_ROOT / "src" / "evaluation" / "m09_analysis.py",
            REPO_ROOT / "tests" / "test_m09_consolidated_analysis.py",
            REPO_ROOT / "scripts" / "run_m09_stage_abc_closure_and_registers.py",
            REPO_ROOT / "scripts" / "run_m09_stage_def_reconstruct_and_replay.py",
            REPO_ROOT / "scripts" / "run_m09_stage_gh_literature_and_claims.py",
            REPO_ROOT / "scripts" / "run_m09_stage_ij_assets_and_notebook21.py",
            REPO_ROOT / "scripts" / "run_m09_stage_klmn_manuscripts_and_qa.py",
            REPO_ROOT / "scripts" / "run_m09_stage_o_packaging.py",
            REPO_ROOT / "notebooks" / "21_M09_consolidated_reproducibility_and_scientific_results.ipynb",
            REPO_ROOT / "notebooks" / "21_M09_consolidated_reproducibility_and_scientific_results.html",
            RUN_DIR / "consolidated_analysis",
            RUN_DIR / "evidence_registers",
            RUN_DIR / "final_sensitivity",
        ],
        "M09_supplementary_scientific_evidence.zip": [
            RUN_DIR / "statistical_replay",
            RUN_DIR / "historical_closure",
            RUN_DIR / "governance",
            RUN_DIR / "execution_records",
            REPO_ROOT / "manuscript" / "final" / "supplementary",
        ],
        "M09_review_package.zip": [
            REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_en_v1.0.docx",
            REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_id_v1.0.docx",
            REPO_ROOT / "manuscript" / "final" / "tables",
            REPO_ROOT / "manuscript" / "final" / "document_qa" / "M09_DOCUMENT_QA_REPORT.md",
            REPO_ROOT / "manuscript" / "final" / "supplementary" / "M09_BILINGUAL_CONSISTENCY_REPORT.md",
            REPO_ROOT / "manuscript" / "final" / "supplementary" / "M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md",
            RUN_DIR / "evidence_registers",
            RUN_DIR / "claim_validation",
            RUN_DIR / "historical_closure" / "M09_PROTECTED_FILE_AFTER_VERIFICATION.csv",
        ],
    }

    zip_results = []
    sha_lines = []
    for zname, srcs in packages.items():
        res = build_and_verify_zip(FOR_REVIEW / zname, srcs)
        zip_results.append(res)
        sha_lines.append(f"{res['zip_sha256']}  for_review/{zname}")

    (FOR_REVIEW / "M09_SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    report = {
        "run_id": RUN_DIR.name,
        "environment_verification": env_res,
        "protected_file_verification": prot_res,
        "archives": zip_results,
    }
    (FOR_REVIEW / "M09_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
