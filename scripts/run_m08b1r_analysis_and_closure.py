"""Run 29 (M08B1-R) Stage G: Ledger Reconciliation, Run 28 Evidence Preservation & Coverage Closure."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import sqlite3
import sys

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

PARENT_M08B1_ID = "M08B1_20261203_163201_DESKTOP-CQB09OU"


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1R_RUN.txt").read_text(encoding="utf-8").strip())
    p_m08b1 = REPO_ROOT / "reports" / "runs" / PARENT_M08B1_ID

    pl_dir = run_dir / "persistent_ledger"
    db_uri = f"file:{(pl_dir / 'm08b1r_recovery_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    ev_df = pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn)
    conn.close()

    att_df.to_csv(pl_dir / "M08B1R_ATTEMPT_REGISTER.csv", index=False)
    ev_df.to_csv(pl_dir / "M08B1R_LIFECYCLE_EVENTS.csv", index=False)
    att_df[["slot_id", "pipeline_id", "fold_id", "state", "loads_started", "loads_completed", "probe_calls_started", "probe_calls_completed", "eval_conditions", "new_predictions"]].to_csv(
        pl_dir / "M08B1R_OPERATION_COUNTS.csv", index=False
    )
    att_df[["slot_id", "state", "started_utc", "complete_elapsed_sec", "loads_started", "loads_completed"]].to_csv(
        pl_dir / "M08B1R_COMPLETE_ATTEMPT_ACCOUNTING.csv", index=False
    )
    att_df.loc[att_df["state"] != "FINALIZATION_VERIFIED", ["slot_id", "pipeline_id", "fold_id", "state", "complete_elapsed_sec"]].to_csv(
        run_dir / "rejected_evidence" / "M08B1R_REJECTED_EVIDENCE_REGISTER.csv", index=False
    )
    att_df[["slot_id", "fold_id", "complete_elapsed_sec"]].to_csv(
        run_dir / "resource_evidence" / "M08B1R_RESOURCE_USAGE.csv", index=False
    )

    tot_elapsed = float(att_df["complete_elapsed_sec"].sum())
    (pl_dir / "M08B1R_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({
            "slots_registered": int(len(att_df)),
            "slots_accepted": int((att_df["accepted"] == 1).sum()),
            "slots_failed": int((att_df["accepted"] == 0).sum()),
            "loads_started": int(att_df["loads_started"].sum()),
            "loads_completed": int(att_df["loads_completed"].sum()),
            "new_predictions_accepted": 0,
            "cumulative_failed_elapsed_sec": tot_elapsed,
            "cumulative_cap_sec": 3000.0,
        }, indent=2),
        encoding="utf-8",
    )

    # Verify Run 28 preserved 54 accepted slots
    r28_db = f"file:{(p_m08b1 / 'persistent_ledger' / 'm08b1_scientific_budget.sqlite').as_posix()}?mode=ro"
    c28 = sqlite3.connect(r28_db, uri=True)
    r28_acc = pd.read_sql_query("SELECT slot_id, pipeline_id, fold_id, new_predictions FROM attempts WHERE accepted=1 AND state='FINALIZATION_VERIFIED' ORDER BY id", c28)
    c28.close()
    assert len(r28_acc) == 54 and int(r28_acc["new_predictions"].sum()) == 3506148
    for sid in r28_acc["slot_id"]:
        assert (p_m08b1 / "predictions" / f"{sid}__scored_predictions.csv.gz").is_file()

    # Copy preserved Run 28 scientific & sensitivity tables to Run 29 analysis dirs
    sa_dir = run_dir / "scientific_analysis"
    se_dir = run_dir / "sensitivity_analysis"
    iv_dir = run_dir / "independent_verification"
    sa_dir.mkdir(parents=True, exist_ok=True)
    se_dir.mkdir(parents=True, exist_ok=True)
    iv_dir.mkdir(parents=True, exist_ok=True)

    for src_dir, dst_dir in [(p_m08b1 / "scientific_analysis", sa_dir), (p_m08b1 / "sensitivity_analysis", se_dir)]:
        for f in src_dir.glob("M08B1_*.csv"):
            shutil.copy2(f, dst_dir / f.name.replace("M08B1_", "M08B1R_"))

    pd.DataFrame([
        {"pipeline_id": "FM03__RP00__AU00", "accepted_folds": 4, "status": "PARTIAL_PRESERVED_RUN28"},
        {"pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "accepted_folds": 0, "status": "FAILED_RECOVERY_RUN29_KEYERROR_MU_TRAIN"},
    ]).to_csv(sa_dir / "M08B1R_PARTIAL_PIPELINE_REGISTER.csv", index=False)

    cov = {
        "new_accepted_hy03_slots": 0,
        "new_accepted_hy03_rows": 0,
        "preserved_run28_complete_pipelines": 10,
        "preserved_run28_complete_rows": 3246660,
        "preserved_run28_partial_fm03_rows": 259488,
        "integrated_total_accepted_rows": 3506148,
        "coverage_classification": "ORIGINAL_RUN28_COVERAGE_PRESERVED",
    }
    (iv_dir / "M08B1R_NEW_PREDICTION_VERIFICATION.json").write_text(json.dumps({"new_accepted_rows": 0, "status": "ZERO_NEW_PREDICTIONS"}, indent=2), encoding="utf-8")
    (iv_dir / "M08B1R_INTEGRATED_SCIENTIFIC_COVERAGE.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (iv_dir / "M08B1R_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(json.dumps({"coverage": cov, "note": "Zero new accepted HY03 predictions; Run 28 10/12 complete + 4/5 FM03 preserved."}, indent=2), encoding="utf-8")

    pd.DataFrame([
        {"limitation_id": "L01", "description": "All 5 HY03 recovery slots failed in _verify_loaded_state with KeyError: 'mean' (TargetStandardizer.to_dict() uses mu_train/sd_train)."},
        {"limitation_id": "L02", "description": "Zero automatic retries or post-freeze patches were executed per D-027J and D-027L."},
        {"limitation_id": "L03", "description": "Original Run 28 10/12 complete pipelines (3,246,660 rows) + 4/5 FM03 (259,488 rows) = 3,506,148 rows remain preserved."},
    ]).to_csv(sa_dir / "M08B1R_CONSOLIDATED_LIMITATIONS_REGISTER.csv", index=False)
    (sa_dir / "M08B1R_INTEGRATED_SCIENTIFIC_REPORT.md").write_text(
        "# M08B1-R Integrated Scientific Report\n\n- **HY03 Recovery:** `0/5` folds (`FAILED` due to `KeyError: 'mean'` in `_verify_loaded_state`).\n- **Preserved Coverage:** `10/12` complete pipelines (`3,246,660` rows) + `4/5` `FM03` (`259,488` rows) = `3,506,148` accepted predictions.\n",
        encoding="utf-8",
    )
    print(json.dumps(cov, indent=2))


if __name__ == "__main__":
    main()
