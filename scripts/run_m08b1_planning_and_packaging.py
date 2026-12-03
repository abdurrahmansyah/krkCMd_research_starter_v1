"""Run 28 (M08B1) Stage G: Proposed LOSO/Future Plans, Protection Verification & Verified Archive Packaging."""

from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import sys
from typing import Dict, List, Tuple

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from scripts.run_m08ar_planning_and_packaging import build_verified_zip

LOSO_MANIFEST = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"


def _add_tree(entries: List[Tuple[Path, str]], base_dir: Path, arc_prefix: str, *, exclude_suffixes: Tuple[str, ...] = (".csv.gz", ".pkl", ".pt", ".npz")) -> None:
    if not base_dir.is_dir():
        return
    for p in sorted(base_dir.rglob("*")):
        if p.is_file() and not any(p.name.endswith(s) for s in exclude_suffixes):
            entries.append((p, f"{arc_prefix}/{p.relative_to(base_dir).as_posix()}"))


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").read_text(encoding="utf-8").strip())
    fp_dir = run_dir / "future_planning"
    fp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Proposed LOSO & Future Planning (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    loso_df = pd.read_csv(LOSO_MANIFEST)
    assert len(loso_df) == 19098
    loso_counts = loso_df["Series"].value_counts().to_dict()

    sa_df = pd.read_csv(run_dir / "scientific_analysis" / "M08B1_COMPLETE_RAW_METRICS.csv")
    pc5 = pd.read_csv(run_dir / "sensitivity_analysis" / "M08B1_PARETO_FRONTIER_C5.csv")
    eff_pids = set(pc5.loc[pc5["is_pareto_efficient"], "pipeline_id"])

    prelim = {"ML01__RP00__AU00", "ML01__RP05__AU02", "ML01__RP05__AU04", "ML01__RP02__AU04", "DL03__RP05__AU03", "HY03_SINGLE_RAW__RP00__AU04_UM01", "FM03__RP00__AU00", "SG06__RP00__AU00"}
    cand_rows = []
    for _, r in sa_df.iterrows():
        pid = r["pipeline_id"]
        inc = pid in prelim or pid in eff_pids
        cand_rows.append({
            "pipeline_id": pid,
            "role_id": r["role_id"],
            "raw_clean_mae_um": r["raw_clean_mae_um"],
            "raw_mean_corrupted_mae_um": r["raw_mean_corrupted_mae_um"],
            "in_pareto_c5": pid in eff_pids,
            "proposed_for_m08b2_loso": inc,
            "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION",
            "rationale": "Pareto C5 / paradigm diversity / robustness representative" if inc else "Dominated or redundant Extra Trees variant",
        })
    pd.DataFrame(cand_rows).to_csv(fp_dir / "M08B1_PROPOSED_M08B2_FINALIST_ROSTER.csv", index=False)

    pd.DataFrame([
        {"series": s, "held_out_rows": int(n), "fitting_rows": int(19098 - n), "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"}
        for s, n in sorted(loso_counts.items())
    ]).to_csv(fp_dir / "M08B1_PROPOSED_LOSO_RESOURCE_PLAN.csv", index=False)

    (fp_dir / "M08B1_PROPOSED_LOSO_PLAN.md").write_text(
        f"# Proposed M08B2 LOSO Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Manifest:** `{LOSO_MANIFEST.name}` (`{len(loso_df)}` rows, SHA-256 `{sha256_file(LOSO_MANIFEST)}`)\n- **Series:** `{loso_counts}`\n",
        encoding="utf-8",
    )
    (fp_dir / "M08B1_PROPOSED_REFERENCE_TRACK_PLAN.md").write_text(
        "# Proposed Reference Track Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Scope:** `RF03` original AED, `RF04` original pretrained DLM, `RF05` retrained DLM kept distinct from primary benchmark.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08B1_PROPOSED_CLUSTER_AWARE_STATISTICAL_PLAN.md").write_text(
        "# Proposed Cluster-Aware Statistical Analysis Plan (M08C)\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Scope:** Paired image-cluster bootstrap across 36 Series+Image clusters, repeated Gridline stages, multiplicity control.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08B1_PROPOSED_NEXT_COMPUTE_BUDGET.yaml").write_text(
        "status: PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION\nm08b2_loso_folds: 4\n",
        encoding="utf-8",
    )
    (fp_dir / "M08B1_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Explicit Researcher Authorization Required\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- Requires explicit approval before `M08B2` (LOSO), `Reference Track`, or `M08C`.\n",
        encoding="utf-8",
    )

    # 2. After-env integrity & historical protection verification
    before_env = json.loads((run_dir / "resource_evidence" / "M08B1_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))["environments"]
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env == after_env)
    assert env_unchanged, "Virtual environment changed during Run 28!"

    (run_dir / "resource_evidence" / "M08B1_AFTER_ENV_INTEGRITY.json").write_text(
        json.dumps({"before_equals_after": env_unchanged, "environments": after_env}, indent=2), encoding="utf-8"
    )

    baseline = json.loads((run_dir / "historical_corrective_audit" / "M08B1_HISTORICAL_PROTECTION_BASELINE.json").read_text(encoding="utf-8"))["protected_files"]
    prot_ok = all(sha256_file(Path(r["path"])) == r["sha256"] for r in baseline if r["exists"])
    assert prot_ok, "Protected historical file modified!"
    (run_dir / "historical_corrective_audit" / "M08B1_HISTORICAL_PROTECTION_AFTER.json").write_text(
        json.dumps({"all_protected_unchanged": prot_ok, "env_unchanged": env_unchanged}, indent=2), encoding="utf-8"
    )

    # 3. Prediction archive index
    db_uri = f"file:{(run_dir / 'persistent_ledger' / 'm08b1_scientific_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    conn.close()

    pred_idx_rows = []
    for _, r in att_df.iterrows():
        pfile = run_dir / "predictions" / f"{r['slot_id']}__scored_predictions.csv.gz"
        pred_idx_rows.append({
            "model_id": r["model_id"], "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"],
            "actual_accepted_rows": int(r["new_predictions"]), "eval_conditions": int(r["eval_conditions"]),
            "file_path": str(pfile), "file_sha256": sha256_file(pfile) if pfile.is_file() else None,
            "disposition": r["state"],
        })
    pd.DataFrame(pred_idx_rows).to_csv(run_dir / "predictions" / "M08B1_PREDICTION_ARCHIVE_INDEX.csv", index=False)

    # 4. Build verified ZIP archives in for_review/
    for_review = REPO_ROOT / "for_review"
    for_review.mkdir(parents=True, exist_ok=True)

    rev_entries: List[Tuple[Path, str]] = []
    for sub in ("governance", "parent_evidence", "historical_corrective_audit", "authorization", "frozen_configurations", "split_verification", "numerical_contracts", "feasibility", "independent_verification", "scientific_analysis", "sensitivity_analysis", "figures", "notebook", "future_planning"):
        _add_tree(rev_entries, run_dir / sub, sub)
    nb_file = REPO_ROOT / "notebooks" / "15_M08B1_five_fold_grouped_sensitivity_analysis.ipynb"
    if nb_file.is_file():
        rev_entries.append((nb_file, f"notebook/{nb_file.name}"))

    exec_entries: List[Tuple[Path, str]] = []
    _add_tree(exec_entries, run_dir / "source_snapshots", "source_snapshots")
    _add_tree(exec_entries, run_dir / "integration_tests", "integration_tests")
    _add_tree(exec_entries, run_dir / "persistent_ledger", "persistent_ledger", exclude_suffixes=())
    _add_tree(exec_entries, run_dir / "attempts", "attempts")
    _add_tree(exec_entries, run_dir / "resource_evidence", "resource_evidence")
    # Explicitly include actual current .py source files!
    for py_p in [
        REPO_ROOT / "scripts" / "run_m08b1_preflight_and_governance.py",
        REPO_ROOT / "scripts" / "run_m08b1_split_repartition_and_augmentation.py",
        REPO_ROOT / "scripts" / "run_m08b1_controller.py",
        REPO_ROOT / "scripts" / "m08b1_fit_worker.py",
        REPO_ROOT / "scripts" / "m08b1_fm03_worker.py",
        REPO_ROOT / "scripts" / "m08b1_scoring_worker.py",
        REPO_ROOT / "scripts" / "run_m08b1_independent_verification_and_analysis.py",
        REPO_ROOT / "scripts" / "run_m08b1_figures_and_notebook.py",
        REPO_ROOT / "scripts" / "run_m08b1_planning_and_packaging.py",
        REPO_ROOT / "src" / "evaluation" / "m08b1_ledger.py",
        REPO_ROOT / "src" / "evaluation" / "m08b1_gates.py",
        REPO_ROOT / "src" / "features" / "m07a_representations.py",
        REPO_ROOT / "src" / "features" / "m08b1_augmentation.py",
        REPO_ROOT / "tests" / "test_m08b1_controller_integration.py",
    ]:
        if py_p.is_file():
            exec_entries.append((py_p, f"actual_source/{py_p.relative_to(REPO_ROOT).as_posix()}"))

    probe_entries: List[Tuple[Path, str]] = []
    for p in sorted((run_dir / "attempts").glob("*/attempt_001/probe_*.csv")) + sorted((run_dir / "attempts").glob("*/attempt_001/probe_summary.json")) + sorted((run_dir / "attempts").glob("*/attempt_001/g08_*.json")):
        probe_entries.append((p, f"{p.parents[1].name}/{p.name}"))
    probe_entries.append((run_dir / "probes" / "M08B1_SYNTHETIC_PROBE_MANIFEST.json", "M08B1_SYNTHETIC_PROBE_MANIFEST.json"))

    data_id_entries: List[Tuple[Path, str]] = []
    _add_tree(data_id_entries, run_dir / "split_verification", "split_verification")
    for p in sorted((run_dir / "evaluation_repartition").glob("M08B1_*")):
        data_id_entries.append((p, f"evaluation_repartition/{p.name}"))
    for p in sorted((run_dir / "augmentation").glob("M08B1_*")):
        data_id_entries.append((p, f"augmentation/{p.name}"))

    pred_groups: Dict[str, List[Tuple[Path, str]]] = {
        "M08B1_prediction_evidence_ML01.zip": [],
        "M08B1_prediction_evidence_ML02_ML05.zip": [],
        "M08B1_prediction_evidence_DL03_HY03.zip": [],
        "M08B1_prediction_evidence_FM03.zip": [],
        "M08B1_prediction_evidence_SG06.zip": [],
    }
    for p in sorted((run_dir / "predictions").glob("*__scored_predictions.csv.gz")):
        if p.name.startswith("ML01__"):
            pred_groups["M08B1_prediction_evidence_ML01.zip"].append((p, p.name))
        elif p.name.startswith(("ML02__", "ML05__")):
            pred_groups["M08B1_prediction_evidence_ML02_ML05.zip"].append((p, p.name))
        elif p.name.startswith(("DL03__", "HY03_")):
            pred_groups["M08B1_prediction_evidence_DL03_HY03.zip"].append((p, p.name))
        elif p.name.startswith("FM03__"):
            pred_groups["M08B1_prediction_evidence_FM03.zip"].append((p, p.name))
        elif p.name.startswith("SG06__"):
            pred_groups["M08B1_prediction_evidence_SG06.zip"].append((p, p.name))

    rej_entries: List[Tuple[Path, str]] = []
    for _, r in att_df.loc[att_df["state"] != "FINALIZATION_VERIFIED"].iterrows():
        adir = run_dir / "attempts" / r["slot_id"] / "attempt_001"
        _add_tree(rej_entries, adir, f"rejected/{r['slot_id']}", exclude_suffixes=(".pkl", ".pt", ".npz"))

    archive_specs = [
        ("M08B1_review_package.zip", rev_entries),
        ("M08B1_execution_evidence.zip", exec_entries),
        ("M08B1_numerical_probe_evidence.zip", probe_entries),
        ("M08B1_data_identity_evidence.zip", data_id_entries),
    ] + list(pred_groups.items())
    if rej_entries:
        archive_specs.append(("M08B1_rejected_evidence.zip", rej_entries))

    archives_meta = []
    for zname, entries in archive_specs:
        if not entries:
            continue
        zp = for_review / zname
        res = build_verified_zip(zp, entries)
        archives_meta.append({"archive": zname, **res})
        print(f"Verified ZIP: {zname} | entries={res['member_count']} | size={res['size_bytes']} | sha256={res['sha256']}")

    sums_txt = "\n".join(f"{a['sha256']}  {a['archive']}" for a in archives_meta) + "\n"
    (for_review / "M08B1_SHA256SUMS.txt").write_text(sums_txt, encoding="utf-8")
    (run_dir / "independent_verification" / "M08B1_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps({"archives": archives_meta}, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
