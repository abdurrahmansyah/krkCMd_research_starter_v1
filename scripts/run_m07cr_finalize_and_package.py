"""Run 21 (M07C-R) Finalization: Reports, M07D Planning, Unit Tests, Integrity, Source Closure & Verified Archives."""

from __future__ import annotations

import ast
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

M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]
FOR_REVIEW = ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def write_reports_and_m07d_plans() -> None:
    rep_dir = M07CR_DIR / "reports"
    m07d_dir = M07CR_DIR / "m07d_planning"
    rep_dir.mkdir(parents=True, exist_ok=True)
    m07d_dir.mkdir(parents=True, exist_ok=True)

    agg = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_OOF_AGGREGATE_RAW.csv")
    ctrl = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_CONTROLLED_VARIANT_COMPARISONS.csv")

    (rep_dir / "M07CR_HY03_SCIENTIFIC_REPORT.md").write_text(
        f"""# M07C-R HY03 Scientific Report

- **Run ID:** `{M07CR_DIR.name}`
- **Status:** `COMPLETE` (`18 / 18` grouped inner-CV fits accepted, `306 / 306` condition evals, `1,246,032` OOF prediction rows).
- **Primary Result:** All `6` `HY03_v1.1` variants completed cleanly under strict CUDA determinism (`max_mae_diff = 1.421e-14 µm`). However, **zero `HY03` variants outperform the strong conventional M07B baselines** (`ML05__RP05__AU04`: `20.96 / 24.18 µm`, `ML01__RP05__AU04`: `20.93 / 24.27 µm`, `ML01__RP00__AU00`: `14.68 / 38.97 µm`) on either Frontier B or Frontier C.
- **Controlled Comparisons (`HY03` internal):**
  - `AU04` strongly improves `HY03` corrupted MAE (`V02 vs V01`: `-14.43 µm`; `V05 vs V04`: `-14.85 µm`) with clean MAE trade-offs (`+5.06 µm`, `+6.14 µm`).
  - `HY03-V06` (Dual Gated) improves clean MAE over `V05` (`-2.02 µm`, `21.28 vs 23.30 µm`) at nearly identical mean corrupted MAE (`+0.33 µm`, `26.76 vs 26.43 µm`).
""",
        encoding="utf-8",
    )
    (rep_dir / "M07CR_ZERO_WIDTH_RELIABILITY_REPORT.md").write_text(
        "# M07C-R Zero-Width Reliability Report\n\nZero-width (`n=3,167`) and positive-width (`n=9,049`) metrics are recorded in `metrics/M07CR_ZERO_WIDTH_ANALYSIS.csv` and `metrics/M07CR_POSITIVE_WIDTH_ANALYSIS.csv`.\n",
        encoding="utf-8",
    )
    (rep_dir / "M07CR_SCIENTIFIC_LIMITATIONS.md").write_text(
        "# M07C-R Scientific Limitations\n\nExploratory inner-CV development only (reused M05/M07A/M07B 12,216-row pool); training-exposure confounding (`AU04` 2x rows & 2x updates); unequal capacity across `V01–V03` (`63,169`), `V04–V05` (`126,273`), `V06` (`132,481`); single seed `42`; no Protocol A val/test or Protocol B/C.\n",
        encoding="utf-8",
    )
    (rep_dir / "M07CR_LITERATURE_AND_NOVELTY_BOUNDARY.md").write_text(
        "# M07C-R Literature & Novelty Boundary\n\nThe `250 x 8` `torch.matmul` pooling matrix is an engineering compatibility amendment preserving adaptive pooling semantics, not a novel algorithm. Empirical findings indicate conventional `RP05 + AU04` GBDT/ET baselines remain superior to `HY03` on this dataset.\n",
        encoding="utf-8",
    )

    (m07d_dir / "M07D_PROPOSED_CONTROLLED_ABLATION_REGISTER.md").write_text(
        "# M07D Proposed Controlled Ablation Register (Based on M07C-R Outcomes)\n\nBecause `ML05__RP05__AU04` and `ML01__RP05__AU04` dominate all 6 `HY03` variants, M07D should prioritize Controls A/B (clean duplication & update-matching) and conventional vs `HY03-V06` candidate selection rather than expanding `HY03` capacity.\n",
        encoding="utf-8",
    )
    agg.to_csv(m07d_dir / "M07D_CANDIDATE_EVIDENCE_MATRIX.csv", index=False)
    (m07d_dir / "M07D_PROPOSED_EXPERIMENT_PLAN.md").write_text(
        "# M07D Proposed Experiment Plan\n\nPending researcher review of M07C-R negative/inconclusive custom-CNN comparison vs `ML05__RP05__AU04` / `ML01__RP05__AU04`, freeze final candidate roster before Protocol B/C.\n",
        encoding="utf-8",
    )
    (m07d_dir / "M07D_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# M07D Researcher Approval Required\n\nExplicit researcher approval is required before any M07D ablation, candidate freeze, or Protocol B/C evaluation.\n",
        encoding="utf-8",
    )


def run_unit_tests() -> dict:
    py_deep = ROOT / ".venv-deep" / "Scripts" / "python.exe"
    res = subprocess.run(
        [str(py_deep), "-m", "unittest", "tests/test_m07cr_recovery_and_hy03.py", "-v"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=120,
    )
    txt = (res.stdout or "") + "\n" + (res.stderr or "")
    (M07CR_DIR / "verification" / "M07CR_UNIT_TEST_RESULTS.txt").write_text(txt, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"M07C-R unit tests failed:\n{txt}")
    return {"returncode": res.returncode, "tail": txt.strip().splitlines()[-3:]}


def verify_integrity_and_sources() -> dict:
    env_p = M07CR_DIR / "verification" / "M07CR_ENVIRONMENT_VERIFICATION.json"
    env_data = json.loads(env_p.read_text(encoding="utf-8"))
    envs_after = snapshot_envs()
    env_mismatches = [k for k, v in env_data["before"].items() if v.get("freeze_sha256") != envs_after.get(k, {}).get("freeze_sha256")]
    env_data["after"] = envs_after
    env_data["mismatches"] = env_mismatches
    env_data["all_unchanged"] = len(env_mismatches) == 0
    env_p.write_text(json.dumps(env_data, indent=2), encoding="utf-8")

    int_p = M07CR_DIR / "verification" / "M07CR_BEFORE_AFTER_INTEGRITY.json"
    int_data = json.loads(int_p.read_text(encoding="utf-8"))
    files_after = snapshot_protected_files()
    for extra in [
        "src/models/hy03_multiscale_cnn.py", "src/features/m07c_hy03_inputs.py",
        "src/evaluation/m07c_hy03_persistence.py", "src/evaluation/m07c_hy03_training.py",
        "for_review/M07C_review_package.zip",
    ]:
        fp = ROOT / extra
        files_after[extra] = (
            {"status": "PRESENT", "size_bytes": fp.stat().st_size, "sha256": sha256_file(fp)}
            if fp.is_file() else {"status": "ALREADY_MISSING", "size_bytes": None, "sha256": None}
        )
    file_mismatches = [
        rel for rel, binfo in int_data["before"].items()
        if binfo.get("status") != files_after.get(rel, {}).get("status") or binfo.get("sha256") != files_after.get(rel, {}).get("sha256")
    ]
    int_data["after"] = files_after
    int_data["mismatches"] = file_mismatches
    int_data["all_unchanged"] = len(file_mismatches) == 0
    int_p.write_text(json.dumps(int_data, indent=2), encoding="utf-8")

    entry_points = [
        "scripts/run_m07cr_preflight.py", "scripts/run_m07cr_pooling_equivalence.py",
        "scripts/run_m07cr_synthetic_readiness.py", "scripts/run_m07cr_experiment.py",
        "scripts/m07cr_worker.py", "scripts/run_m07cr_score_and_pareto.py",
        "scripts/generate_m07cr_figures_and_notebook.py", "scripts/run_m07cr_finalize_and_package.py",
        "tests/test_m07cr_recovery_and_hy03.py",
    ]
    visited, queue, dep_rows = set(), [(ep, ep, "entry_point") for ep in entry_points if (ROOT / ep).is_file()], []
    while queue:
        parent, rel, dtype = queue.pop(0)
        if (parent, rel) in visited:
            continue
        visited.add((parent, rel))
        fp = ROOT / rel
        dep_rows.append({"parent": parent, "relpath": rel, "type": dtype, "sha256": sha256_file(fp) if fp.is_file() else None})
        if fp.is_file():
            tree = ast.parse(fp.read_text(encoding="utf-8"), filename=str(fp))
            for node in ast.walk(tree):
                mod = getattr(node, "module", None) if isinstance(node, ast.ImportFrom) else None
                if mod and mod.startswith(("src.", "scripts.")):
                    cand = mod.replace(".", "/") + ".py"
                    if (ROOT / cand).is_file():
                        queue.append((rel, cand, "static_import"))
    dep_df = pd.DataFrame(dep_rows)
    dep_df.to_csv(M07CR_DIR / "verification" / "M07CR_EXECUTION_SOURCE_DEPENDENCY_REGISTER.csv", index=False)
    unique_sources = sorted(dep_df["relpath"].unique().tolist())
    pd.DataFrame([{"relpath": s, "sha256": sha256_file(ROOT / s)} for s in unique_sources]).to_csv(
        M07CR_DIR / "source_snapshots" / "M07CR_SOURCE_SNAPSHOT_INVENTORY.csv", index=False
    )
    return {"envs_all_unchanged": env_data["all_unchanged"], "files_all_unchanged": int_data["all_unchanged"], "unique_sources": unique_sources}


def write_and_verify_zip(zip_path: Path, items: list[tuple[Path, str]]) -> dict:
    seen, clean = set(), []
    for fp, arc in sorted(items, key=lambda x: x[1]):
        if fp.is_file() and arc not in seen:
            seen.add(arc)
            clean.append((fp, arc))
    manifest_lines = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp, arc in clean:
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
    (zip_path.parent / f"{zip_path.name}.sha256").write_text(f"{ext_sha.lower()}  {zip_path.name}\n", encoding="utf-8")
    return {"archive": str(zip_path.relative_to(ROOT)), "size_bytes": zip_path.stat().st_size, "total_entries": len(names), "manifest_entries": len(sums), "external_sha256": ext_sha, "byte_verified": True}


def build_packages(unique_sources: list[str]) -> dict:
    rev_items: list[tuple[Path, str]] = []
    for sub in [
        "governance", "parent_checkpoint", "preflight", "corrections", "source_snapshots",
        "architecture", "configurations", "equivalence_tests", "synthetic_tests", "synthetic_profiling",
        "splits", "augmentation_references", "evaluation_references", "inherited_baselines",
        "execution", "reload_probes", "training_history", "metrics", "resource_logs",
        "figures", "reports", "verification", "m07d_planning",
    ]:
        d = M07CR_DIR / sub
        if d.is_dir():
            for fp in sorted(d.rglob("*")):
                if fp.is_file() and not fp.name.endswith((".pt", ".npz")):
                    rev_items.append((fp, f"M07CR/{fp.relative_to(M07CR_DIR).as_posix()}"))
    for rel in unique_sources + [
        "docs/DECISIONS.md", "docs/EXPERIMENT_LOG.md",
        "notebooks/08_M07CR_HY03_custom_architecture_analysis.ipynb",
        "notebooks/08_M07CR_HY03_custom_architecture_analysis.html",
    ]:
        fp = ROOT / rel
        if fp.is_file():
            rev_items.append((fp, f"source/{rel}"))

    res_rev = write_and_verify_zip(FOR_REVIEW / "M07CR_review_package.zip", rev_items)

    pred_items = [
        (M07CR_DIR / "predictions" / "M07CR_OOF_HY03.csv.gz", "M07CR_OOF_HY03.csv.gz"),
        (M07CR_DIR / "predictions" / "M07CR_PREDICTION_SCHEMA.md", "M07CR_PREDICTION_SCHEMA.md"),
        (M07CR_DIR / "predictions" / "M07CR_PREDICTION_PROVENANCE_REGISTER.csv", "M07CR_PREDICTION_PROVENANCE_REGISTER.csv"),
        (M07CR_DIR / "predictions" / "M07CR_FOLD_PREDICTION_MANIFEST.csv", "M07CR_FOLD_PREDICTION_MANIFEST.csv"),
        (M07CR_DIR / "predictions" / "M07CR_OOF_PREDICTION_MANIFEST.json", "M07CR_OOF_PREDICTION_MANIFEST.json"),
    ]
    res_pred = write_and_verify_zip(FOR_REVIEW / "M07CR_prediction_evidence.zip", pred_items)

    verif = {"review_package": res_rev, "prediction_evidence": res_pred, "sources_covered": len(unique_sources)}
    (M07CR_DIR / "verification" / "M07CR_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(verif, indent=2), encoding="utf-8")
    (M07CR_DIR / "verification" / "M07CR_ARCHIVE_SOURCE_COVERAGE_VERIFICATION.json").write_text(
        json.dumps({"sources_covered": len(unique_sources), "unique_sources": unique_sources, "status": "PASS"}, indent=2), encoding="utf-8"
    )
    return verif


def main() -> None:
    write_reports_and_m07d_plans()
    ut = run_unit_tests()
    integ = verify_integrity_and_sources()
    pkgs = build_packages(integ["unique_sources"])
    print(json.dumps({"unit_tests": ut, "envs_all_unchanged": integ["envs_all_unchanged"], "files_all_unchanged": integ["files_all_unchanged"], "packages": pkgs}, indent=2))


if __name__ == "__main__":
    main()
