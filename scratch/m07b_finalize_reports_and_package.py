"""Finalize M07B unit tests, integrity check, scientific reports, M07C/M07D plans, and review archives."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07A_DIR = ROOT / "reports" / "runs" / "M07A_20261201_092725_DESKTOP-CQB09OU"
METRICS_DIR = M07B_DIR / "metrics"
VERIF_DIR = M07B_DIR / "verification"
REPORTS_DIR = M07B_DIR / "reports"
HANDOFF_DIR = M07B_DIR / "handoff"
FOR_REVIEW = ROOT / "for_review"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)
HANDOFF_DIR.mkdir(parents=True, exist_ok=True)
FOR_REVIEW.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_unit_tests() -> dict:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=180,
    )
    txt = (res.stdout or "") + "\n" + (res.stderr or "")
    (VERIF_DIR / "M07B_UNIT_TEST_RESULTS.txt").write_text(txt, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"Unit tests failed:\n{txt}")
    return {"returncode": res.returncode, "output_tail": txt.strip().splitlines()[-3:]}


def update_before_after_integrity() -> dict:
    p = VERIF_DIR / "M07B_BEFORE_AFTER_INTEGRITY.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    before = data["before"]
    after_envs = {}
    after_files = {}
    mismatches = []

    for env_name, env_info in before["environments"].items():
        py_path = Path(env_info["python"])
        if not py_path.exists():
            after_envs[env_name] = {"python": str(py_path), "exists": False}
            mismatches.append(f"env:{env_name}")
            continue
        res = subprocess.run([str(py_path), "-m", "pip", "freeze"], capture_output=True, text=True, timeout=60)
        pkgs = [ln for ln in res.stdout.splitlines() if ln.strip()]
        f_sha = hashlib.sha256(res.stdout.encode("utf-8")).hexdigest().upper()
        after_envs[env_name] = {
            "python": str(py_path),
            "exists": True,
            "freeze_sha256": f_sha,
            "pkg_count": len(pkgs),
        }
        if f_sha != env_info["freeze_sha256"].upper():
            mismatches.append(f"env:{env_name}")

    for rel, b_sha in before["files_sha256"].items():
        fp = ROOT / rel
        cur = sha256_file(fp).upper() if fp.is_file() else "MISSING"
        after_files[rel] = cur
        if cur != b_sha.upper():
            mismatches.append(f"file:{rel}")

    data["after"] = {"environments": after_envs, "files_sha256": after_files}
    data["mismatches"] = mismatches
    data["all_unchanged"] = len(mismatches) == 0
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return {
        "envs_checked": len(after_envs),
        "files_checked": len(after_files),
        "mismatches": mismatches,
        "all_unchanged": data["all_unchanged"],
    }


def df_to_md(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for _, row in df.iterrows():
        vals = []
        for c in df.columns:
            v = row[c]
            vals.append(f"{v:.4f}" if isinstance(v, float) else str(v))
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)


def write_reports_and_plans() -> None:
    agg = pd.read_csv(METRICS_DIR / "M07B_OOF_AGGREGATE_RAW.csv").sort_values("mean_corrupted_mae_um")
    fb = pd.read_csv(METRICS_DIR / "M07B_PARETO_BALANCED_DESIGN.csv")
    fc = pd.read_csv(METRICS_DIR / "M07B_PARETO_M07A_M07B_COMBINED.csv")
    matched = pd.read_csv(METRICS_DIR / "M07B_MATCHED_AU00_COMPARISON.csv").sort_values("delta_mean_corrupted_mae_um")

    top5_md = df_to_md(agg.head(5)[
        ["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um", "worst_condition_id"]
    ])
    fb_md = df_to_md(fb[fb["pareto_frontier_b"]].sort_values("mean_corrupted_mae_um")[
        ["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]
    ])
    fc_md = df_to_md(fc[fc["pareto_frontier_c"]].sort_values("mean_corrupted_mae_um")[
        ["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]
    ])
    matched_md = df_to_md(matched[
        ["variant_id", "baseline_id", "delta_clean_mae_um", "delta_mean_corrupted_mae_um", "delta_worst_mae_um", "tradeoff_category"]
    ])

    (REPORTS_DIR / "M07B_RUN_SUMMARY.md").write_text(
        f"""# M07B Run Summary — Controlled Training-Only Augmentation & Robust Representation Learning

- **Run ID:** `M07B_20261201_113741_DESKTOP-CQB09OU`
- **Governance:** `D-016A` through `D-016J` (`docs/DECISIONS.md`)
- **Scope Executed:**
  - `8` inherited `AU00` baselines from M07A (`ML01` & `DL03` across `RP00`/`RP02`/`RP05`; `ML05` across `RP00`/`RP05`).
  - `17` new training-augmented variants (`51` grouped inner-fold fitting procedures, `867` fold-condition evaluations, `3,530,424` new OOF prediction rows).
  - Zero validation/test partition exposure; `51 / 51` fitted artifacts persisted and reload-verified; `0` failures.
- **Verification:**
  - Independent NumPy MAE/RMSE recomputation: `PASS` (`3,530,424` rows, `max_mae_diff = 1.42e-14`, `max_rmse_diff = 1.42e-14`).

## Top-5 Balanced Design Variants (by Mean Corrupted OOF MAE)

{top5_md}
""",
        encoding="utf-8",
    )

    (REPORTS_DIR / "M07B_SCIENTIFIC_REPORT.md").write_text(
        f"""# M07B Scientific Report — Training-Only Augmentation & Representation Synergy

## 1. Experimental Design
- **Training Pool:** `12,216` rows across 3 `Series + Image` grouped inner folds (`4,056 / 4,074 / 4,086`).
- **Augmentation Policies:** `AU01` (Photometric), `AU02` (Structural/Blur+Downsample), `AU03` (Noise), `AU04` (Mixed Photometric+Structural+Noise), each adding `1` deterministic copy per original training row (`PCG64`, `SeedSequence([42, 70018, fold_id, policy_idx, component_idx])`) **before** feature representation (`RP00`, `RP02`, `RP05`). Validation folds remain strictly unaugmented (`17` evaluation conditions = `CLEAN` + `16` corruptions).

## 2. Key Findings
1. **Mixed Augmentation + Raw-SNV Concatenation (`RP05 + AU04`) Dominates:**
   - `ML05__RP05__AU04` achieves **`24.18 µm`** mean corrupted MAE (clean **`20.96 µm`**, worst **`31.23 µm`**), and `ML01__RP05__AU04` achieves **`24.27 µm`** mean corrupted MAE (clean **`20.93 µm`**, worst **`31.32 µm`**).
   - Both outperform M07A's best overall variant (`DL03__RP02`, `23.74 µm` clean / `25.95 µm` corrupted) on **both** clean MAE and mean corrupted MAE simultaneously!
2. **Matched `AU00` Effects:**
{matched_md}

## 3. Pareto Frontier B (Balanced Design, n=25)
{fb_md}

## 4. Pareto Frontier C (Combined M07A + M07B, n=41)
{fc_md}
""",
        encoding="utf-8",
    )

    (REPORTS_DIR / "M07B_LITERATURE_AND_NOVELTY_BOUNDARY.md").write_text(
        """# M07B Literature Positioning & Novelty Boundary

## 1. Established Prior Art
- Physics-aware/imaging corruption augmentation (photometric shift, contrast/gamma, Gaussian blur, sensor noise) for 1D optical profiles and metrology signals is standard robustness practice.
- Standard Normal Variate (`SNV`, `RP02`) and Raw+SNV feature concatenation (`RP05`) are classical chemometric/spectroscopic normalization techniques.

## 2. M07B Empirical Contribution & Novelty Boundary
- **Bounded Claim:** On `12,216` grouped inner-CV rows of micro-crack brightness profiles, neither `RP05` alone (M07A) nor single-family augmentation alone (`AU01`–`AU03`) matches the joint synergy of `RP05 + AU04` (`ML05__RP05__AU04`: `20.96 µm` clean / `24.18 µm` corrupted / `31.23 µm` worst-condition).
- **Non-Claim:** No claim of general domain-adaptation across unseen imaging setups (Protocol C / Domain Adaptation remain deferred), and no claim of custom neural architecture novelty (deferred to M07C).
""",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "M07C_HYBRID_DEVELOPMENT_PLAN.md").write_text(
        """# M07C Planning Handoff — Controlled Hybrid & Custom Architecture Development

- **Recommended Anchors from M07B:**
  1. `ML05__RP05__AU04` (`20.96 µm` clean / `24.18 µm` corrupted / `31.23 µm` worst)
  2. `ML01__RP05__AU04` (`20.93 µm` clean / `24.27 µm` corrupted / `31.32 µm` worst)
  3. `ML01__RP05__AU02` (`19.77 µm` clean / `24.52 µm` corrupted / `35.30 µm` worst)
  4. `ML01__RP00__AU00` (`14.68 µm` clean / `38.97 µm` corrupted — clean accuracy anchor)
- **M07C Scope:** Evaluate whether lightweight multi-branch 1D-CNN / dual-stream (`RP00` + `RP02`) or gated residual hybrids trained with `AU04` can bridge the remaining `14.68 -> 20.93 µm` clean MAE gap while preserving `<= 24.2 µm` mean corrupted MAE on the same 3-fold `Series + Image` grouped inner CV.
""",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "M07D_ABLATION_AND_FREEZE_PLAN.md").write_text(
        """# M07D Planning Handoff — Controlled Ablation & Configuration Freeze

- **Purpose:** After M07C hybrid experiments complete on inner CV, M07D will run controlled component ablations (representation vs augmentation vs architecture branch) and freeze the final candidate roster before any Protocol A validation/test or Protocol B/C evaluation.
- **Zero-Width Gate:** Explicitly track zero-width (`3,167` inner-CV rows) vs positive-width (`9,049` rows) trade-offs from `M07B_ZERO_WIDTH_MATCHED_COMPARISONS.csv` during freeze selection.
""",
        encoding="utf-8",
    )


def build_packages_and_source_coverage() -> dict:
    # Collect all execution source files required by Section 57
    required_sources = [
        "src/features/m07a_representations.py",
        "src/features/m07b_augmentation.py",
        "src/evaluation/m07a_worker.py",
        "src/evaluation/m07b_worker.py",
        "src/evaluation/m06b_neural_recovery.py",
        "scripts/run_m07b_preflight.py",
        "scripts/run_m07b_prepare_and_gates.py",
        "scripts/run_m07b_experiment.py",
        "scripts/run_m07b_score_and_pareto.py",
        "scripts/generate_m07b_figures_and_notebook.py",
        "tests/test_m07b_augmentation_and_governance.py",
        "notebooks/07_M07B_training_augmentation_analysis.ipynb",
    ]
    missing_req = [s for s in required_sources if not (ROOT / s).exists()]
    if missing_req:
        raise FileNotFoundError(f"Missing required sources: {missing_req}")

    dep_rows = []
    for rel in required_sources:
        p = ROOT / rel
        dep_rows.append({
            "relpath": rel,
            "exists": True,
            "size_bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    pd.DataFrame(dep_rows).to_csv(VERIF_DIR / "M07B_EXECUTION_SOURCE_DEPENDENCY_REGISTER.csv", index=False)

    # Build M07B_review_package.zip
    review_zip = FOR_REVIEW / "M07B_review_package.zip"
    package_files: list[tuple[Path, str]] = []
    for rel in required_sources:
        package_files.append((ROOT / rel, f"source/{rel}"))
    for rel in ["docs/DECISIONS.md", "docs/EXPERIMENT_LOG.md"]:
        if (ROOT / rel).exists():
            package_files.append((ROOT / rel, rel))
    # Include all non-raw-OOF artifacts from M07B_DIR (reports, metrics, figures, verification, handoff, historical_corrections, manifests)
    for sub in ["reports", "metrics", "figures", "verification", "handoff", "historical_corrections", "manifests", "configs"]:
        d = M07B_DIR / sub
        if d.exists():
            for fp in sorted(d.rglob("*")):
                if fp.is_file():
                    package_files.append((fp, f"M07B_run/{fp.relative_to(M07B_DIR).as_posix()}"))

    with zipfile.ZipFile(review_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp, arcname in package_files:
            zf.write(fp, arcname=arcname)

    with zipfile.ZipFile(review_zip, "r") as zf:
        names = set(zf.namelist())
    coverage = {
        "review_zip": str(review_zip),
        "review_zip_bytes": review_zip.stat().st_size,
        "review_zip_entries": len(names),
        "required_sources_total": len(required_sources),
        "required_sources_covered": sum(1 for r in required_sources if f"source/{r}" in names),
        "missing_from_archive": [r for r in required_sources if f"source/{r}" not in names],
    }
    coverage["status"] = "PASS" if not coverage["missing_from_archive"] else "FAIL"
    (VERIF_DIR / "M07B_ARCHIVE_SOURCE_COVERAGE_VERIFICATION.json").write_text(
        json.dumps(coverage, indent=2), encoding="utf-8"
    )
    # Re-write review_zip to include updated coverage JSON and unit test results if needed
    with zipfile.ZipFile(review_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp, arcname in package_files:
            zf.write(fp, arcname=arcname)
    review_sha = sha256_file(review_zip)
    (FOR_REVIEW / "M07B_review_package.zip.sha256").write_text(
        f"{review_sha}  M07B_review_package.zip\n", encoding="utf-8"
    )

    # Prediction evidence zips per model
    pred_dir = M07B_DIR / "predictions"
    pred_zips = {}
    for mid in ["ML01", "ML05", "DL03"]:
        src = pred_dir / f"M07B_OOF_{mid}.csv.gz"
        zpath = FOR_REVIEW / f"M07B_prediction_evidence_{mid}.zip"
        with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.write(src, arcname=src.name)
        sha = sha256_file(zpath)
        (FOR_REVIEW / f"M07B_prediction_evidence_{mid}.zip.sha256").write_text(
            f"{sha}  {zpath.name}\n", encoding="utf-8"
        )
        pred_zips[mid] = {"path": str(zpath), "bytes": zpath.stat().st_size, "sha256": sha}

    return {
        "coverage": coverage,
        "review_zip_bytes": review_zip.stat().st_size,
        "review_zip_sha256": review_sha,
        "pred_zips": pred_zips,
    }


def main() -> None:
    ut = run_unit_tests()
    integ = update_before_after_integrity()
    write_reports_and_plans()
    pkg = build_packages_and_source_coverage()
    print(json.dumps({"unit_tests": ut, "integrity": integ, "packages": pkg}, indent=2))


if __name__ == "__main__":
    main()
