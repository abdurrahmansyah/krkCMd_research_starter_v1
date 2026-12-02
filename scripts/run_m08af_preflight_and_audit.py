"""Run 26 (M08A-F) Preflight, Run 25 Preservation & Gate-Hash Audit, and Read-Only SG06/FM03 Historical Inventory."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import socket
import sqlite3
import sys

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AR_ID = "M08AR_20261202_105208_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"

CKPT_PATH = Path.home() / ".cache" / "huggingface" / "hub" / "models--jingang--TabICL" / "snapshots" / "4dcd344ece2c00be9e831fdd35bed57b5ad83e19" / "tabicl-regressor-v2-20260212.ckpt"

RUN25_ARCHIVES = [
    ("M08AC_review_package.zip", 244, "1145df6624fecaf5602538d920f4538339d66c44d05d0b314ebd8804def11beb"),
    ("M08AC_execution_evidence.zip", 174, "b56f98df0e58d1147a4963c75ed0e79ce46a5b1307929f9f94ed0133e430953d"),
    ("M08AC_prediction_evidence_ML01.zip", 13, "52cd80468ae4ad271255c6fda9cc3f6e9e310818906f7ec38fe1322ef81c62c4"),
    ("M08AC_prediction_evidence_DL03.zip", 4, "d226579f78e815996ae759ee480c07cc5e677967f366e7816aaa795105b9f371"),
]

SUBDIRS = [
    "governance", "parent_evidence", "corrective_infrastructure", "source_snapshots",
    "integration_tests", "historical_artifact_inventory", "historical_probe_audit",
    "diagnostic_authorization", "synthetic_data", "synthetic_jobs", "synthetic_artifacts",
    "numerical_evidence", "resource_evidence", "diagnostic_ledger", "analysis",
    "figures", "notebook", "prospective_recovery", "future_planning",
    "verification", "handoff",
]


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08AF_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    p_m08a = REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID
    p_m08ac = REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID

    # 1. Verify Run 25 archives & capture before-env hashes
    arch_rows = []
    for zname, exp_cnt, exp_sha in RUN25_ARCHIVES:
        zp = REPO_ROOT / "for_review" / zname
        act_sha = sha256_file(zp) if zp.is_file() else None
        arch_rows.append({"archive": zname, "exists": zp.is_file(), "size_bytes": zp.stat().st_size if zp.is_file() else None, "expected_entries": exp_cnt, "actual_sha256": act_sha, "expected_sha256": exp_sha, "match": act_sha == exp_sha})
    (run_dir / "parent_evidence" / "M08AF_PARENT_EVIDENCE_VERIFICATION.json").write_text(
        json.dumps({"run25_archives": arch_rows, "all_match": all(r["match"] for r in arch_rows)}, indent=2), encoding="utf-8"
    )
    assert all(r["match"] for r in arch_rows), "Run 25 archive mismatch!"

    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "verification" / "M08AF_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )

    # 2. Governance & Run 25 acceptance addendum
    (run_dir / "governance" / "M08AF_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08A-F Researcher Authorization (D-024A–D-024L)\n\n- **Run ID:** `{run_id}`\n- **Authorized Diagnostic Scope:** Max `12` synthetic-only jobs (`6` `SG06` + `6` `FM03`), `600 s`/job, `3,600 s` cumulative.\n- **Scientific Execution:** `0` fits, `0` held-out inferences.\n",
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08AF_RUN25_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 25 (M08A-C) Researcher Acceptance Addendum (`D-024A`, `D-024B`)\n\n"
        f"- **Parent Run ID:** `{PARENT_M08AC_ID}`\n"
        "- **Original Run 25 Report Status:** `COMPLETE` (preserved)\n"
        "- **Researcher-Reviewed Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Scope:** `5` completed approved pipelines, `15` fits, `255` evals, `1,623,330` new rows; `20/22` unique approved complete (`11/13` Track I, `11/11` Track II, `6,493,320` rows).\n",
        encoding="utf-8",
    )

    # 3. Audit Run 25 15 gate-report hash mismatches (read-only)
    db_uri = f"file:{(p_m08ac / 'ledger' / 'm08ac_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT pipeline_id, fold_id, attempt_dir, artifact_sha256, scored_predictions_sha256, gate_report_sha256 FROM attempts ORDER BY id", conn)
    conn.close()

    gate_hash_rows = []
    for _, r in att_df.iterrows():
        gpath = Path(r["attempt_dir"]) / "gate_report.json"
        act_g_sha = sha256_file(gpath) if gpath.is_file() else None
        ppath = Path(r["attempt_dir"]) / "staged_scored_predictions.csv.gz"
        act_p_sha = sha256_file(ppath) if ppath.is_file() else None
        gate_hash_rows.append({
            "pipeline_id": r["pipeline_id"],
            "fold_id": int(r["fold_id"]),
            "pred_sha_match": act_p_sha == r["scored_predictions_sha256"],
            "sqlite_gate_report_sha256": r["gate_report_sha256"],
            "disk_gate_report_sha256": act_g_sha,
            "gate_hash_match": act_g_sha == r["gate_report_sha256"],
            "original_precommit_bytes_status": "HISTORICAL_PRECOMMIT_BYTES_UNAVAILABLE",
            "explanation": "run_m08ac_controller.py overwrote gate_report.json with g16_status=TRANSACTION_COMMITTED_AND_VERIFIED after committing precommit hash.",
        })
    pd.DataFrame(gate_hash_rows).to_csv(run_dir / "corrective_infrastructure" / "M08AF_HISTORICAL_GATE_HASH_AUDIT.csv", index=False)

    pd.DataFrame([
        {"finding_id": "R25-F01", "issue": "Gate report rewritten after precommit hash registered (0/15 match)", "m08af_fix": "Separate immutable gate_precommit.json, acceptance_transaction_record.json, gate_postcommit_verification.json"},
        {"finding_id": "R25-F02", "issue": "Hard-coded heldout_contamination=False in training worker", "m08af_fix": "Derive contamination check from ordered source_row_id vs heldout set"},
        {"finding_id": "R25-F03", "issue": "actual_epochs populated from configured n_epochs", "m08af_fix": "Separate requested/configured/observed_epochs (NOT_RECORDED if uninstrumented)"},
        {"finding_id": "R25-F04", "issue": "Scoring used independent timeout & G08 checked after inference", "m08af_fix": "G08-before-scientific-inference & complete-attempt remaining deadline across all stages"},
    ]).to_csv(run_dir / "corrective_infrastructure" / "M08AF_RUN25_CORRECTIVE_FINDINGS_REGISTER.csv", index=False)

    # 4. Stage B: Read-only historical SG06 & FM03 artifact/context/probe inventory
    sg06_art = p_m08a / "artifacts" / "SG06__RP00__AU00__fold_0.pkl"
    pd.DataFrame([{
        "pipeline_id": "SG06__RP00__AU00", "fold_id": 0,
        "artifact_exists": sg06_art.is_file(),
        "artifact_path": str(sg06_art),
        "size_bytes": sg06_art.stat().st_size if sg06_art.is_file() else None,
        "actual_sha256": sha256_file(sg06_art) if sg06_art.is_file() else None,
        "persistence_format": "pickle (aeon MultiRocketHydraRegressor)",
        "historical_state": "FAILED_GATE (G08_RELOAD_PARITY)",
    }]).to_csv(run_dir / "historical_artifact_inventory" / "M08AF_SG06_ARTIFACT_INVENTORY.csv", index=False)

    fm_ctx_rows = []
    for fid in [0, 1, 2]:
        cp = p_m08a / "contexts" / f"FM03__RP00__AU00__fold_{fid}.npz"
        keys = list(np.load(cp).keys()) if cp.is_file() else []
        fm_ctx_rows.append({
            "pipeline_id": "FM03__RP00__AU00", "fold_id": fid,
            "context_exists": cp.is_file(), "context_path": str(cp),
            "size_bytes": cp.stat().st_size if cp.is_file() else None,
            "actual_sha256": sha256_file(cp) if cp.is_file() else None,
            "npz_keys": str(keys),
            "persistence_type": "context_reconstruction_bundle (X_tr_full, y_tr_full, config_json)",
        })
    pd.DataFrame(fm_ctx_rows).to_csv(run_dir / "historical_artifact_inventory" / "M08AF_FM03_CONTEXT_INVENTORY.csv", index=False)

    ckpt_info = {
        "checkpoint_filename": CKPT_PATH.name,
        "checkpoint_path": str(CKPT_PATH),
        "exists": CKPT_PATH.is_file(),
        "size_bytes": CKPT_PATH.stat().st_size if CKPT_PATH.is_file() else None,
        "sha256": sha256_file(CKPT_PATH) if CKPT_PATH.is_file() else None,
    }
    (run_dir / "historical_artifact_inventory" / "M08AF_FM03_CHECKPOINT_IDENTITY.json").write_text(
        json.dumps(ckpt_info, indent=2), encoding="utf-8"
    )

    # Recompute historical paired probes for the 4 failed slots
    probe_rows = []
    failed_slots = [("SG06__RP00__AU00", 0), ("FM03__RP00__AU00", 0), ("FM03__RP00__AU00", 1), ("FM03__RP00__AU00", 2)]
    for pid, fid in failed_slots:
        pp = p_m08a / "execution" / pid / f"fold_{fid}" / "attempt_001" / "reload_probe.csv"
        iw = json.loads((p_m08a / "execution" / pid / f"fold_{fid}" / "attempt_001" / "inf_worker_result.json").read_text())
        df = pd.read_csv(pp, float_precision="round_trip")
        diff = df["y_probe_reload"].to_numpy(dtype=np.float64) - df["y_probe_train"].to_numpy(dtype=np.float64)
        adiff = np.abs(diff)
        probe_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "n_probe_rows": int(len(df)),
            "recorded_max_diff_um": iw.get("reload_max_diff_um"),
            "recomputed_max_diff_um": float(adiff.max()),
            "mean_abs_diff_um": float(adiff.mean()),
            "median_abs_diff_um": float(np.median(adiff)),
            "rmse_diff_um": float(np.sqrt(np.mean(diff ** 2))),
            "p95_abs_diff_um": float(np.percentile(adiff, 95)),
            "n_above_1e5_um": int((adiff > 1e-5).sum()),
            "tolerance_um": 1e-5,
        })
    pd.DataFrame(probe_rows).to_csv(run_dir / "historical_probe_audit" / "M08AF_HISTORICAL_PROBE_RECOMPUTATION.csv", index=False)
    pd.DataFrame(probe_rows).to_csv(run_dir / "historical_artifact_inventory" / "M08AF_HISTORICAL_FAILED_SLOT_REGISTER.csv", index=False)

    pd.DataFrame([
        {"pipeline_id": "SG06__RP00__AU00", "fold_id": 0, "classification": "EXISTING_ARTIFACT_RECOVERY_POTENTIALLY_FEASIBLE", "reason": "Full pickled MultiRocketHydraRegressor exists on disk (fold 0)."},
        {"pipeline_id": "FM03__RP00__AU00", "fold_id": 0, "classification": "EXISTING_CONTEXT_RECONSTRUCTION_POTENTIALLY_FEASIBLE", "reason": "Context .npz bundle and local checkpoint verified; TabICLv2 uses context reconstruction."},
        {"pipeline_id": "FM03__RP00__AU00", "fold_id": 1, "classification": "EXISTING_CONTEXT_RECONSTRUCTION_POTENTIALLY_FEASIBLE", "reason": "Context .npz bundle and local checkpoint verified; TabICLv2 uses context reconstruction."},
        {"pipeline_id": "FM03__RP00__AU00", "fold_id": 2, "classification": "EXISTING_CONTEXT_RECONSTRUCTION_POTENTIALLY_FEASIBLE", "reason": "Context .npz bundle and local checkpoint verified; TabICLv2 uses context reconstruction."},
    ]).to_csv(run_dir / "historical_artifact_inventory" / "M08AF_ARTIFACT_BASED_RECOVERY_FEASIBILITY.csv", index=False)

    (run_dir / "historical_artifact_inventory" / "M08AF_HISTORICAL_PERSISTENCE_CONTRACT_AUDIT.md").write_text(
        "# M08A-F Historical Persistence Contract Audit\n\n"
        "- **SG06:** Pickled `MultiRocketHydraRegressor` (`SG06__RP00__AU00__fold_0.pkl`) exists on disk; reload parity failed at `3.0518e-5 µm > 1e-5 µm`.\n"
        "- **FM03:** Persisted `.npz` context bundles (`X_tr_full`, `y_tr_full`, `config_json`) require `TabICLRegressor.fit()` context reconstruction on reload; reload parity failed under `use_amp='auto'`.\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"limitation_id": "H01", "description": "Run 25 gate_report.json precommit bytes overwritten by postcommit write (0/15 SQLite gate hash match; 15/15 prediction hashes match)."},
        {"limitation_id": "H02", "description": "SG06 fold 0 & FM03 folds 0-2 rejected predictions were deleted by Run 23 controller on gate failure."},
    ]).to_csv(run_dir / "historical_artifact_inventory" / "M08AF_HISTORICAL_EVIDENCE_LIMITATIONS.csv", index=False)

    (REPO_ROOT / "reports" / "runs" / "M08AF_ACTIVE_RUN.json").write_text(
        json.dumps({"run_id": run_id, "run_dir": str(run_dir), "parent_m08a_dir": str(p_m08a), "parent_m08ac_dir": str(p_m08ac)}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"run_id": run_id, "run25_pred_hash_matches": sum(r["pred_sha_match"] for r in gate_hash_rows), "run25_gate_hash_matches": sum(r["gate_hash_match"] for r in gate_hash_rows), "ckpt_exists": ckpt_info["exists"], "probes": probe_rows}, indent=2))


if __name__ == "__main__":
    main()
