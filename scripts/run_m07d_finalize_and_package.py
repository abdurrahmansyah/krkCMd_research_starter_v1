"""Run 22 (M07D) Finalization: Reports, Finalist Proposals, M08 Planning, Unit Tests, Integrity & Verified Archives."""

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
import yaml

from scripts.run_m07c_preflight import PROTECTED_FILES, snapshot_envs, snapshot_protected_files

M07CR_DIR = ROOT / "reports" / "runs" / "M07CR_20261201_161551_DESKTOP-CQB09OU"
M07D_DIR = sorted((ROOT / "reports" / "runs").glob("M07D_*"))[-1]
FOR_REVIEW = ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def write_reports_and_proposals() -> None:
    rep_dir = M07D_DIR / "reports"
    fin_dir = M07D_DIR / "finalist_proposals"
    m08_dir = M07D_DIR / "m08_planning"
    for d in [rep_dir, fin_dir, m08_dir]:
        d.mkdir(parents=True, exist_ok=True)

    fc = pd.read_csv(M07D_DIR / "metrics" / "M07D_PARETO_FRONTIER_C.csv")
    front_c = fc[fc["pareto_frontier_c"]].sort_values("clean_mae_um")

    (rep_dir / "M07D_SCIENTIFIC_REPORT.md").write_text(
        f"""# M07D Scientific Report — Controlled Augmentation Attribution

- **Run ID:** `{M07D_DIR.name}`
- **Eligible Scope:** `7` new variants (`21 / 21` grouped fits accepted via 16-point gate, `357` evals, `1,453,704` rows, `3,724.84 s` / `21,600.0 s`); `DL03__RP05__AU04_UM01` blocked (`BLOCKED_UPDATE_COUNT_MISMATCH`: `8,890 != 8,820` updates/fold & `coslog4`/`flat_cos` schedule confounding).
- **Key Attribution Conclusions:**
  1. **Clean Duplication (`CD01 - AU00`):** Negligible or negative effect on robustness (`-0.48` to `+2.07 µm` corrupted MAE).
  2. **Augmentation Diversity (`AU04 - CD01`):** Drives essentially the entire robustness gain (`-13.62` to `-16.50 µm` corrupted MAE; `-95.59` to `-106.66 µm` worst-condition MAE) alongside the clean (`+3.98` to `+6.88 µm`) and zero-width (`+6.18` to `+11.40 µm`) trade-offs.
  3. **Update-Matched Augmentation (`AU04_UM01 - AU00`, `6,400 == 6,400` updates):** `HY03_SINGLE_RAW__AU04_UM01` (50 epochs) achieves `20.4119 µm` clean / `24.3435 µm` mean corrupted MAE (`-16.8387 µm` vs `AU00`) and enters Global Pareto Frontier C!
""",
        encoding="utf-8",
    )

    pd.DataFrame([
        ("L01", "Reused 3-fold M05 inner CV", "Adaptive selection bias; not confirmatory", "Confirmed"),
        ("L02", "Single seed (42)", "No multi-seed variance estimate", "Confirmed"),
        ("L03", "RealMLP AU04_UM01 blocked", "drop_last=True & coslog4 schedule confounding", "Confirmed"),
        ("L04", "Training/eval family overlap", "Photometric disturbances appear in both train aug and eval", "Confirmed"),
    ], columns=["id", "limitation", "consequence", "status"]).to_csv(rep_dir / "M07D_LIMITATIONS_REGISTER.csv", index=False)

    # Model Registry Status Reconciliation (all 32 IDs preserved)
    reg = yaml.safe_load((ROOT / "configs" / "model_registry.yaml").read_text(encoding="utf-8"))
    reg_rows = []
    for cat_name, cat_data in reg.get("categories", {}).items():
        if isinstance(cat_data, list):
            for item in cat_data:
                mid = item.get("id", item.get("model_id"))
                reg_rows.append({"model_id": mid, "category": cat_name, "name": item.get("name"), "registry_preserved": True})
    pd.DataFrame(reg_rows).to_csv(fin_dir / "M07D_MODEL_REGISTRY_STATUS_RECONCILIATION.csv", index=False)

    # Proposed Finalist Evidence Matrix & Roster
    finalist_roles = [
        ("ML01__RP00__AU00", "A_BEST_CLEAN_ACCURACY", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("ML05__RP05__AU04", "B_BEST_MEAN_ROBUSTNESS_AND_EFFICIENCY", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("ML01__RP05__AU04", "C_STRONG_CONVENTIONAL_ROBUSTNESS", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("HY03_SINGLE_RAW__AU04_UM01", "H_CUSTOM_CNN_PARETO_REPRESENTATIVE", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("ML01__RP05__AU02", "C_INTERMEDIATE_TRADEOFF", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("ML01__RP02__AU04", "D_BEST_WORST_CONDITION_RELIABILITY", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("DL03__RP05__AU03", "E_BEST_ZERO_WIDTH_RELIABILITY", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
        ("HY03-V06", "H_DUAL_GATED_CNN_COMPARATOR", "PROPOSED_AWAITING_RESEARCHER_APPROVAL"),
    ]
    fin_rows = []
    for vid, role, st in finalist_roles:
        sub = fc[fc["variant_id"] == vid]
        if len(sub) == 1:
            r = sub.iloc[0]
            fin_rows.append({
                "variant_id": vid, "scientific_role": role,
                "clean_mae_um": float(r["clean_mae_um"]),
                "mean_corrupted_mae_um": float(r["mean_corrupted_mae_um"]),
                "worst_condition_mae_um": float(r["worst_condition_mae_um"]),
                "on_global_frontier_c": bool(r["pareto_frontier_c"]),
                "approval_status": st,
            })
    pd.DataFrame(fin_rows).to_csv(fin_dir / "M07D_PROPOSED_FINALIST_EVIDENCE_MATRIX.csv", index=False)

    (fin_dir / "M07D_PROPOSED_FINALIST_ROSTER.md").write_text(
        """# M07D Proposed Finalist Roster (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)

1. **`ML05__RP05__AU04`** — Primary Robustness & Efficiency Finalist (`20.96 µm` clean / `24.18 µm` mean corrupted / `31.23 µm` worst).
2. **`ML01__RP05__AU04`** — Extra Trees Robustness Finalist (`20.93 µm` clean / `24.27 µm` mean corrupted / `31.32 µm` worst).
3. **`HY03_SINGLE_RAW__AU04_UM01`** — Custom Spatial CNN Representative (`20.41 µm` clean / `24.34 µm` mean corrupted / `32.46 µm` worst, Pareto-optimal).
4. **`ML01__RP05__AU02` & `ML01__RP05__AU01`** — Intermediate Clean–Robustness Trade-off Finalists.
5. **`ML01__RP00__AU00`** — Clean-Accuracy Anchor (`14.68 µm` clean / `38.97 µm` corrupted).
6. **`DL03__RP05__AU03`** — Zero-Width Reliability Comparator (`16.28 µm` clean / `37.96 µm` corrupted / `9.90 µm` zero-width).
7. **`ML01__RP02__AU04`** — Worst-Condition Anchor (`25.86 µm` clean / `27.00 µm` corrupted / `30.27 µm` worst).
""",
        encoding="utf-8",
    )
    (fin_dir / "M07D_PROPOSED_FROZEN_PIPELINE_SPECIFICATIONS.yaml").write_text(
        yaml.safe_dump({"status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION", "proposed_finalists": [r["variant_id"] for r in fin_rows]}, sort_keys=False),
        encoding="utf-8",
    )

    # Future M08 Planning (all PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    for fname, title, body in [
        ("M08A_PROPOSED_PROTOCOL_B_EXECUTION_PLAN.md", "M08A Proposed Protocol B (3-Fold Series + Image) Execution Plan",
         "Stricter grouped internal evaluation of development-selected pipelines using the existing 3-fold `Series + Image` outer manifest; future `AU04` matrices must be generated strictly within each outer fitting fold."),
        ("M08B_PROPOSED_FIVE_FOLD_SENSITIVITY_PLAN.md", "M08B Proposed 5-Fold Sensitivity Plan",
         "Sensitivity evaluation on the existing 5-fold `Series + Image` manifest restricted to approved finalists."),
        ("M08B_PROPOSED_LOSO_EXECUTION_PLAN.md", "M08B Proposed Protocol C (LOSO) Execution Plan",
         "Leave-One-Series-Out evaluation across the 4 concrete series; not equivalent to external specimen validation."),
        ("M08C_PROPOSED_STATISTICAL_ANALYSIS_PLAN.md", "M08C Proposed Statistical Analysis Plan",
         "Paired image-cluster bootstrap with multiplicity control pre-registered prior to M08 execution."),
        ("REFERENCE_TRACK_PROPOSED_EXECUTION_PLAN.md", "Separate Reference Track Proposed Execution Plan",
         "Separate evaluation of `RF03` (AED), `RF04` (pretrained DLM), and `RF05` (retrained DLM)."),
        ("M08_RESEARCHER_APPROVAL_REQUIRED.md", "M08 Researcher Approval Required",
         "Explicit researcher approval is required to authorize the finalist roster and any M08 / Protocol B / LOSO / Reference Track execution."),
    ]:
        (m08_dir / fname).write_text(f"# {title}\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n{body}\n", encoding="utf-8")


def run_unit_tests() -> dict:
    py_deep = ROOT / ".venv-deep" / "Scripts" / "python.exe"
    res = subprocess.run(
        [str(py_deep), "-m", "unittest", "tests/test_m07d_governance_and_acceptance.py", "-v"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=120,
    )
    txt = (res.stdout or "") + "\n" + (res.stderr or "")
    (M07D_DIR / "verification" / "M07D_UNIT_TEST_RESULTS.txt").write_text(txt, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"M07D unit tests failed:\n{txt}")
    return {"returncode": res.returncode, "tail": txt.strip().splitlines()[-3:]}


def verify_integrity_and_sources() -> dict:
    env_p = M07D_DIR / "verification" / "M07D_ENVIRONMENT_VERIFICATION.json"
    env_data = json.loads(env_p.read_text(encoding="utf-8"))
    envs_after = snapshot_envs()
    env_mismatches = [k for k, v in env_data["before"].items() if v.get("freeze_sha256") != envs_after.get(k, {}).get("freeze_sha256")]
    env_data["after"] = envs_after
    env_data["mismatches"] = env_mismatches
    env_data["all_unchanged"] = len(env_mismatches) == 0
    env_p.write_text(json.dumps(env_data, indent=2), encoding="utf-8")

    int_p = M07D_DIR / "verification" / "M07D_BEFORE_AFTER_INTEGRITY.json"
    int_data = json.loads(int_p.read_text(encoding="utf-8"))
    files_after = snapshot_protected_files()
    for extra in [
        f"reports/runs/{M07CR_DIR.name}/predictions/M07CR_OOF_HY03.csv.gz",
        "for_review/M07CR_review_package.zip",
        "for_review/M07CR_prediction_evidence.zip",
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
        "scripts/run_m07d_preflight_and_audit.py", "scripts/run_m07d_cd01_and_schedule_audit.py",
        "scripts/run_m07d_readiness_and_freeze.py", "scripts/m07d_training_worker.py",
        "scripts/m07d_inference_worker.py", "scripts/run_m07d_controller.py",
        "scripts/run_m07d_score.py", "scripts/generate_m07d_figures_and_notebook.py",
        "scripts/run_m07d_finalize_and_package.py", "tests/test_m07d_governance_and_acceptance.py",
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
    dep_df.to_csv(M07D_DIR / "verification" / "M07D_EXECUTION_SOURCE_DEPENDENCY_REGISTER.csv", index=False)
    unique_sources = sorted(dep_df["relpath"].unique().tolist())
    pd.DataFrame([{"relpath": s, "sha256": sha256_file(ROOT / s)} for s in unique_sources]).to_csv(
        M07D_DIR / "source_snapshots" / "M07D_SOURCE_SNAPSHOT_INVENTORY.csv", index=False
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
        "governance", "parent_checkpoint", "preflight", "corrective_audit", "source_snapshots",
        "configurations", "splits", "inherited_baselines", "schedule_audit", "synthetic_readiness",
        "execution", "reload_probes", "training_history", "metrics", "resource_logs",
        "figures", "reports", "verification", "finalist_proposals", "m08_planning",
    ]:
        d = M07D_DIR / sub
        if d.is_dir():
            for fp in sorted(d.rglob("*")):
                if fp.is_file() and not fp.name.endswith((".pt", ".pkl", ".npz", ".sqlite")):
                    rev_items.append((fp, f"M07D/{fp.relative_to(M07D_DIR).as_posix()}"))
    for fp in sorted((M07D_DIR / "controls").glob("*.csv")):
        rev_items.append((fp, f"M07D/controls/{fp.name}"))
    for rel in unique_sources + [
        "docs/DECISIONS.md", "docs/EXPERIMENT_LOG.md",
        "notebooks/09_M07D_controlled_augmentation_attribution_analysis.ipynb",
        "notebooks/09_M07D_controlled_augmentation_attribution_analysis.html",
    ]:
        fp = ROOT / rel
        if fp.is_file():
            rev_items.append((fp, f"source/{rel}"))

    res_rev = write_and_verify_zip(FOR_REVIEW / "M07D_review_package.zip", rev_items)

    pred_items = [
        (M07D_DIR / "predictions" / "M07D_OOF_CONTROLS.csv.gz", "M07D_OOF_CONTROLS.csv.gz"),
        (M07D_DIR / "predictions" / "M07D_PREDICTION_SCHEMA.md", "M07D_PREDICTION_SCHEMA.md"),
        (M07D_DIR / "predictions" / "M07D_PREDICTION_PROVENANCE_REGISTER.csv", "M07D_PREDICTION_PROVENANCE_REGISTER.csv"),
        (M07D_DIR / "predictions" / "M07D_FOLD_PREDICTION_MANIFEST.csv", "M07D_FOLD_PREDICTION_MANIFEST.csv"),
        (M07D_DIR / "predictions" / "M07D_OOF_PREDICTION_MANIFEST.json", "M07D_OOF_PREDICTION_MANIFEST.json"),
    ]
    res_pred = write_and_verify_zip(FOR_REVIEW / "M07D_prediction_evidence.zip", pred_items)

    verif = {"review_package": res_rev, "prediction_evidence": res_pred, "sources_covered": len(unique_sources)}
    (M07D_DIR / "verification" / "M07D_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(verif, indent=2), encoding="utf-8")
    return verif


def main() -> None:
    write_reports_and_proposals()
    ut = run_unit_tests()
    integ = verify_integrity_and_sources()
    pkgs = build_packages(integ["unique_sources"])
    print(json.dumps({"unit_tests": ut, "envs_all_unchanged": integ["envs_all_unchanged"], "files_all_unchanged": integ["files_all_unchanged"], "packages": pkgs}, indent=2))


if __name__ == "__main__":
    main()
