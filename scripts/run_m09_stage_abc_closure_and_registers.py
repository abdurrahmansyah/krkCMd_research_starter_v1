"""Run 34 (M09) Stages A, B, C:
Run directory, before-env & protected-file baselines, Run 33 formal closure & erratum,
32-model participation register, and 152-slot Master Accepted Prediction Allowlist.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import socket
import sys

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RUN33_DIR = REPO_ROOT / "reports" / "runs" / "M08C_20261204_121442_DESKTOP-CQB09OU"
RUN32_DIR = REPO_ROOT / "reports" / "runs" / "M08RB_20261204_110854_DESKTOP-CQB09OU"
RUN30_DIR = REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU"
RUN28_DIR = REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU"


def create_run_dir() -> Path:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_dir = REPO_ROOT / "reports" / "runs" / f"M09_{ts}_{host}"
    for sub in [
        "governance", "historical_closure", "evidence_registers", "identity_verification",
        "source_snapshots", "final_sensitivity", "consolidated_analysis", "statistical_replay",
        "independent_verification", "execution_records", "literature", "claim_validation",
        "manuscript_planning", "publication_tables", "publication_figures", "notebook",
        "manuscripts", "supplementary", "document_qa", "final_reports", "handoff",
    ]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    return run_dir


def run_stages_ab(run_dir: Path) -> None:
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "historical_closure" / "M09_FINAL_ENVIRONMENT_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_dir.name, "phase": "before", "environments": env_before}, indent=2),
        encoding="utf-8",
    )

    protected = [
        REPO_ROOT / "AGENT.md",
        REPO_ROOT / "configs" / "model_registry.yaml",
        RAW_CSV,
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat",
        REPO_ROOT / "src" / "reference" / "aed_original_port_v1.py",
        REPO_ROOT / "src" / "reference" / "aed_original_port_v2.py",
        RUN33_DIR / "resampling_draws" / "M08C_CLUSTER_MULTIPLICITY_MATRICES.npz",
        RUN33_DIR / "persistent_ledger" / "m08c_statistical_budget.sqlite",
        REPO_ROOT / "manuscript" / "templates" / "Template_2Kolom_Elsevier.docx",
        REPO_ROOT / "manuscript" / "krkCMd_paper_en_v0.3.docx",
        REPO_ROOT / "manuscript" / "krkCMd_paper_id_v0.3.docx",
    ]
    pd.DataFrame([
        {"path": str(p), "exists": p.exists(), "size_bytes": p.stat().st_size if p.exists() else None, "sha256": sha256_file(p) if p.exists() else None}
        for p in protected
    ]).to_csv(run_dir / "historical_closure" / "M09_PROTECTED_FILE_REGISTER.csv", index=False)

    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    idx = dec_txt.find("## D-032A")
    (run_dir / "governance" / "M09_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M09 Exact Researcher Authorization (D-032A–D-032L)\n\nStatus: `APPROVED BY RESEARCHER`\n\n" + dec_txt[idx:].strip() + "\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M09_RUN33_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# M09 Run 33 Researcher Acceptance Addendum\n\n"
        "- **Run 33 ID:** `M08C_20261204_121442_DESKTOP-CQB09OU`\n"
        "- **Overall Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Infrastructure Status:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Evidence:** `5` verified ZIPs (`166` entries, `161` internal checksums), `21/21` prediction-member hashes, `2,272,662` original AE values (`0` discrepancy), `20,000` saved draws (`280,000` derived slots, `279,034` valid, `966` undefined secondary), `7` primary endpoints, max effect discrepancy `~3.60e-14 µm`, max interval discrepancy `~1.24e-14 µm`.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M09_RUN33_STATISTICAL_AND_INFRASTRUCTURE_ERRATUM.md").write_text(
        "# M09 Run 33 Statistical & Infrastructure Erratum (D-032D)\n\n"
        "1. Seven endpoints were specified before M08C resampling but after descriptive benchmark outcome access (not preregistered before all outcome access).\n"
        "2. Recorded `9.094 s` covers the bootstrap-verification cycle, not the full statistical workflow.\n"
        "3. Notebook 20 used absolute workstation paths.\n"
        "4. Descriptive sensitivity corrections required in M09 Stage D: `C2` LOSO direction reversal (`+0.2946 -> -0.6388 µm`), exact 5-fold `FM03` vs `E01` common support (`15,264` rows), primary restricted `C6` (`15,264` rows), LOSO `C5` Series-balanced, and LOSO per-Series `C4`/`C5`.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M09_FINAL_SCIENTIFIC_AND_STATISTICAL_CLOSURE.md").write_text(
        "# M09 Final Scientific & Statistical Closure\n\n"
        "All model development, screening, HPO, enhancement, Protocol B (`7,142,652` rows), 5-fold (`3,506,148` rows), LOSO (`2,597,328` rows), Reference Track (`RF03`/`RF04`/`RF05`), and M08C statistical resampling (`20,000` draws) cycles are formally **CLOSED** (`13,246,128` accepted outer AI prediction rows; `19,098` original observations).\n",
        encoding="utf-8",
    )


def run_stage_c_registers(run_dir: Path) -> None:
    ed = run_dir / "evidence_registers"

    # 1. Master 152-slot accepted prediction allowlist (66 Protocol B + 54 5-fold + 32 LOSO)
    pb_allow = pd.read_csv(RUN33_DIR / "historical_provenance" / "M08C_ACCEPTED_PREDICTION_SOURCE_ALLOWLIST.csv")
    pb_allow["protocol"] = "Protocol_B_3Fold"

    b1_rows = []
    for f in sorted((RUN28_DIR / "predictions").glob("*.csv.gz")):
        parts = f.name.split("__")
        pid = "__".join(parts[:-2])
        fold_num = int(parts[-2].replace("F", ""))
        b1_rows.append({
            "protocol": "Protocol_B5_5Fold",
            "pipeline_id": pid,
            "fold": fold_num,
            "run_id": RUN28_DIR.name,
            "provenance": "PARTIAL_FM03_4_OF_5" if pid == "FM03__RP00__AU00" else "ACCEPTED_5FOLD_COMPLETE",
            "file_path": str(f.relative_to(REPO_ROOT)),
            "sha256": sha256_file(f),
        })

    b2_rows = []
    for f in sorted((RUN30_DIR / "predictions").glob("*.csv.gz")):
        parts = f.name.split("__")
        pid = "__".join(parts[:-2])
        fold_num = int(parts[-2].replace("L", ""))
        b2_rows.append({
            "protocol": "Protocol_C_LOSO",
            "pipeline_id": pid,
            "fold": fold_num,
            "run_id": RUN30_DIR.name,
            "provenance": "ACCEPTED_LOSO_COMPLETE",
            "file_path": str(f.relative_to(REPO_ROOT)),
            "sha256": sha256_file(f),
        })

    master_allow = pd.concat([pb_allow, pd.DataFrame(b1_rows), pd.DataFrame(b2_rows)], ignore_index=True)
    assert len(master_allow) == 152, f"Expected 152 outer slots (66+54+32), got {len(master_allow)}"
    master_allow.to_csv(ed / "M09_MASTER_ACCEPTED_PREDICTION_ALLOWLIST.csv", index=False)

    # 2. 32-model participation register
    reg_yaml = yaml.safe_load((REPO_ROOT / "configs" / "model_registry.yaml").read_text(encoding="utf-8"))
    models_list = []
    for cat_key, items in reg_yaml.get("categories", {}).items():
        if isinstance(items, list):
            for item in items:
                if isinstance(item, dict) and "id" in item:
                    item = dict(item)
                    item["category"] = cat_key
                    models_list.append(item)
    assert len(models_list) == 32, f"Expected 32 models in registry, got {len(models_list)}"
    pb_pids = set(pb_allow["pipeline_id"].unique())
    b1_pids = {r["pipeline_id"] for r in b1_rows}
    b2_pids = {r["pipeline_id"] for r in b2_rows}
    part_rows = []
    for m in models_list:
        mid = m["id"]
        in_pb = any(p == mid or p.startswith(mid + "__") or p.startswith(mid + "_") for p in pb_pids)
        in_5f = any(p == mid or p.startswith(mid + "__") or p.startswith(mid + "_") for p in b1_pids)
        in_loso = any(p == mid or p.startswith(mid + "__") or p.startswith(mid + "_") for p in b2_pids)
        part_rows.append({
            "permanent_id": mid,
            "name": m.get("name", ""),
            "status_registry": m.get("status", ""),
            "in_primary_3fold": in_pb,
            "in_5fold_sensitivity": in_5f,
            "in_loso": in_loso,
            "reference_track": mid in {"RF03", "RF04", "RF05"},
        })
    pd.DataFrame(part_rows).to_csv(ed / "M09_FINAL_32_MODEL_PARTICIPATION_REGISTER.csv", index=False)

    # 3. Master milestone register
    pd.DataFrame([
        {"milestone": "M00-M03", "role": "Baseline, registry, env readiness, frozen splits", "coverage": "32 IDs registered; 3/5/LOSO manifests"},
        {"milestone": "M04-M05C", "role": "Screening (23 eligible) & HPO (95 slots, 92 completed, 17,858.169s)", "coverage": "Frozen Track I+II configs"},
        {"milestone": "M06-M06B", "role": "Comparative robustness & neural recovery", "coverage": "CLOSED_WITH_DOCUMENTED_LIMITATIONS"},
        {"milestone": "M07A-D", "role": "Representation (RP00-05), Aug (AU00-04), HY03 v1.1, CD01 attribution", "coverage": "CLOSED"},
        {"milestone": "M08A/AC/AFR", "role": "Primary Protocol B 3-fold", "coverage": "22/22 complete (66 slots, 7,142,652 rows)"},
        {"milestone": "M08B1/B1R", "role": "5-fold grouped sensitivity", "coverage": "10/12 complete + FM03 4/5 (54 slots, 3,506,148 rows)"},
        {"milestone": "M08B2", "role": "Protocol C LOSO", "coverage": "8/8 complete (32 slots, 2,597,328 rows)"},
        {"milestone": "M08R-A/B", "role": "Reference Track (RF03/RF04/RF05)", "coverage": "CLOSED (stored AED/DLM, RF03 CLEAN failed, RF05 blocked)"},
        {"milestone": "M08C", "role": "Cluster-aware bootstrap (7 endpoints, 20,000 draws)", "coverage": "COMPLETE_SEVEN_ENDPOINT_FAMILY"},
        {"milestone": "M09", "role": "Consolidated reproducibility & bilingual manuscripts", "coverage": "ACTIVE"},
    ]).to_csv(ed / "M09_MASTER_MILESTONE_EVIDENCE_REGISTER.csv", index=False)

    pd.read_csv(RUN33_DIR / "historical_provenance" / "M08C_HISTORICAL_FOLD_PROVENANCE_REGISTER.csv").to_csv(
        ed / "M09_FINAL_PROVENANCE_REGISTER.csv", index=False
    )
    pd.DataFrame([
        {"item": "HY03 5-fold predictions", "status": "UNAVAILABLE", "reason": "M08B1 loader error & M08B1-R KeyError: 'mean'"},
        {"item": "FM03 5-fold Fold 0", "status": "FAILED_G08", "reason": "Context reconstruction discrepancy 0.1241 > 0.10 um"},
        {"item": "RF03 P01-P16 predictions", "status": "NOT_AUTHORIZED_HALTED", "reason": "CLEAN reproduction gate failed (18,725/19,098 px, 13 boundary stacks)"},
        {"item": "RF04 corrupted DLM predictions", "status": "UNAVAILABLE", "reason": "MATLAB & Deep Learning Toolbox absent"},
        {"item": "RF05 Protocol B predictions", "status": "BLOCKED_PROCEDURE_IDENTITY", "reason": "LR schedule conflict (D-030I vs M05C constant 0.001)"},
    ]).to_csv(ed / "M09_FINAL_UNAVAILABLE_EVIDENCE_REGISTER.csv", index=False)


def main() -> None:
    run_dir = create_run_dir()
    run_stages_ab(run_dir)
    run_stage_c_registers(run_dir)
    print(json.dumps({"run_dir": str(run_dir), "status": "STAGES_ABC_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
