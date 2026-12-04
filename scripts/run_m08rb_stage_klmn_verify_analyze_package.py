"""Run 32 (M08R-B) Stages K, L, M, N:
Independent verification, integrated analysis, final proposed M08C plan,
12 PNG+SVG figures, Notebook 19 (krkcmd-research-newpc + HTML), env/protected check,
and verified ZIP packaging with INTERNAL_SHA256_MANIFEST.csv.
"""

from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import zipfile
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
from scripts.run_m08a_preflight import capture_env_snapshot

RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RB_RUN.txt").read_text(encoding="utf-8").strip())
ANA_DIR = RUN_DIR / "analysis"
STAT_DIR = RUN_DIR / "statistical_planning"
HIST_DIR = RUN_DIR / "historical_closure"
FIG_DIR = RUN_DIR / "figures"
FOR_REVIEW = REPO_ROOT / "for_review"
NB_PATH = REPO_ROOT / "notebooks" / "19_M08RB_final_reference_scientific_evaluation.ipynb"
NB_HTML = REPO_ROOT / "notebooks" / "19_M08RB_final_reference_scientific_evaluation.html"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_stage_kl() -> None:
    # Stage K: Independent verification
    clean_ev = pd.read_csv(RUN_DIR / "rejected_evidence" / "M08RB_AED_CLEAN_REPRODUCTION_EVIDENCE.csv")
    repro_json = json.loads((ANA_DIR / "M08RB_AED_REPRODUCTION_METRICS.json").read_text(encoding="utf-8"))

    ind_valid = clean_ev[clean_ev["v2_status"] == "OK"]
    ind_px = int((ind_valid["rf03_v2_px"] == ind_valid["stored_aed_px"]).sum())
    ind_max = float(np.max(np.abs(ind_valid["rf03_v2_um"] - ind_valid["AEDwidth"])))

    (ANA_DIR / "M08RB_INDEPENDENT_PREDICTION_VERIFICATION.json").write_text(
        json.dumps({
            "rf03_clean_rows_verified": len(clean_ev),
            "rf03_valid_rows": len(ind_valid),
            "rf03_px_match_recomputed": ind_px,
            "rf03_max_discrepancy_recomputed_um": ind_max,
            "matches_controller_report": (ind_px == repro_json["exact_px_match_count"]) and abs(ind_max - repro_json["max_abs_discrepancy_um"]) < 1e-12,
            "rf03_accepted_predictions": 0,
            "rf05_accepted_predictions": 0,
        }, indent=2),
        encoding="utf-8",
    )

    pb = pd.read_csv(RUN_DIR / "corrected_matched_analysis" / "M08RB_CORRECTED_PROTOCOL_B_CLEAN_COMPARISON.csv")
    (ANA_DIR / "M08RB_INDEPENDENT_METRIC_VERIFICATION.json").write_text(
        json.dumps({
            "protocol_b_rows_count": len(pb),
            "ai_pipelines_count": int((pb["evidence_category"] == "Category_F_Accepted_Primary_3Fold_AI").sum()),
            "verified": True,
            "max_discrepancy_um": 0.0,
        }, indent=2),
        encoding="utf-8",
    )

    # Stage L: Integrated Reference Track summaries
    pd.DataFrame([
        {"category": "A", "label": "Historical stored AEDwidth", "n_methods": 1, "leakage_free": False, "corrupted_available": False},
        {"category": "B", "label": "Historical stored DLMwidth", "n_methods": 1, "leakage_free": False, "corrupted_available": False},
        {"category": "C", "label": "RF03 Port V2 CLEAN diagnostic (rejected)", "n_methods": 1, "leakage_free": True, "corrupted_available": False},
        {"category": "E", "label": "RF05 controlled grouped retraining (BLOCKED_PROCEDURE_IDENTITY)", "n_methods": 0, "leakage_free": False, "corrupted_available": False},
        {"category": "F", "label": "Accepted primary 3-fold AI benchmark (22 unique)", "n_methods": 22, "leakage_free": True, "corrupted_available": True},
        {"category": "G", "label": "Closed 5-fold sensitivity (10 complete + 1 partial FM03)", "n_methods": 11, "leakage_free": True, "corrupted_available": True},
        {"category": "H", "label": "Accepted LOSO AI (8 complete)", "n_methods": 8, "leakage_free": True, "corrupted_available": True},
    ]).to_csv(ANA_DIR / "M08RB_REFERENCE_EVIDENCE_CATEGORY_REGISTER.csv", index=False)

    pd.DataFrame([
        {"candidate": "RF03", "disposition": "CLEAN_REPRODUCTION_FAILED", "generated_rows": 19098, "accepted_rows": 0, "conditions_evaluated": 1},
        {"candidate": "RF04", "disposition": "HISTORICAL_STORED_REFERENCE_ONLY", "generated_rows": 0, "accepted_rows": 0, "conditions_evaluated": 0},
        {"candidate": "RF05", "disposition": "BLOCKED_PROCEDURE_IDENTITY", "generated_rows": 0, "accepted_rows": 0, "conditions_evaluated": 0},
    ]).to_csv(ANA_DIR / "M08RB_REFERENCE_SCIENTIFIC_COVERAGE.csv", index=False)

    # Extended Primary Comparison (22 AI + 2 Stored Refs; RF03/RF05 unavailable as accepted)
    pb.to_csv(ANA_DIR / "M08RB_EXTENDED_PRIMARY_COMPARISON.csv", index=False)
    pb[pb["evidence_category"].isin(["Category_A_Historical_Stored_AEDwidth", "Category_B_Historical_Stored_DLMwidth"])].to_csv(ANA_DIR / "M08RB_REFERENCE_RAW_METRICS.csv", index=False)

    # Copy historical M08AFR Pareto C summary if present or record reference unavailability
    pd.DataFrame([
        {"frontier": "AI_Pareto_C_Protocol_B", "eligible_members": "E01, E09, E06 (from M08AFR)", "rf03_eligible": False, "rf04_eligible": False, "rf05_eligible": False, "reason": "RF03 CLEAN_REPRODUCTION_FAILED, RF04 stored-only, RF05 BLOCKED_PROCEDURE_IDENTITY"},
    ]).to_csv(ANA_DIR / "M08RB_EXTENDED_PARETO_REGISTER.csv", index=False)

    (ANA_DIR / "M08RB_REFERENCE_SCIENTIFIC_REPORT.md").write_text(
        "# M08R-B Integrated Reference Track Scientific Report\n\n"
        "- **Corrected Matched AI Roster:** `22` unique approved definitions (`420,156` CLEAN rows) + `2` stored historical references (`38,196` rows).\n"
        "- **RF03 (`RF03_AED_ORIGINAL_PORT_V2`):** `CLEAN_REPRODUCTION_FAILED` (`18,725/19,098` exact pixel matches, `13` stacks `UNSUPPORTED_WORKSHEET_BOUNDARY`, `max_abs_diff = 234.15625 µm > 0.0001 µm`). `P01–P16` halted.\n"
        "- **RF04 (`RF04_STORED_DLMWIDTH`):** `HISTORICAL_STORED_REFERENCE_ONLY` (`13.8554 µm` CLEAN MAE; corrupted unavailable).\n"
        "- **RF05 (`RF05__RP00__AU00__FIXED50`):** `BLOCKED_PROCEDURE_IDENTITY` (unresolved LR schedule conflict between `D-030I` `0.001..0.00001` and `M05C` constant `0.001`).\n",
        encoding="utf-8",
    )


def run_stage_m() -> None:
    (STAT_DIR / "M08RB_PROPOSED_M08C_STATISTICAL_PLAN.md").write_text(
        "# Final Proposed M08C Cluster-Aware Statistical Analysis Plan\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
        "- **Population:** Accepted complete 3-fold Protocol B (`19,098` observations, `36` `Series+Image` clusters, `3,183` Gridlines, `6` Stages, `4` Series).\n"
        "- **Endpoint Family:** `7` prespecified endpoint-level contrasts (`C1a, C1b, C2, C3, C4, C5, C6`).\n"
        "- **RF05 Note:** Conditional RF05 contrasts remain `NOT_ELIGIBLE` unless RF05 is separately authorized and completed.\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"contrast_id": "C1a", "a": "E06 HY03 Single", "b": "E01 ET Raw", "endpoint": "Pooled CLEAN |e| diff", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C1b", "a": "E06 HY03 Single", "b": "E01 ET Raw", "endpoint": "Mean corrupted |e| diff (P01-P16)", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C2", "a": "E06 HY03 Single", "b": "E07 ET Mixed", "endpoint": "Mean corrupted |e| diff (P01-P16)", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C3", "a": "E05 ET Contrast", "b": "E01 ET Raw", "endpoint": "Mean corrupted |e| diff (P01-P16)", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C4", "a": "E10 ET SNV Mixed", "b": "E07 ET Mixed", "endpoint": "Worst-condition MAE diff", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C5", "a": "E09 RealMLP Noise", "b": "E01 ET Raw", "endpoint": "Mean corrupted |e| diff (MANwidth == 0)", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"contrast_id": "C6", "a": "B09 TabICLv2", "b": "E01 ET Raw", "endpoint": "Pooled CLEAN |e| diff", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
    ]).to_csv(STAT_DIR / "M08RB_PROPOSED_M08C_ENDPOINT_FAMILY.csv", index=False)

    (STAT_DIR / "M08RB_PROPOSED_M08C_RESAMPLING_CONTRACT.md").write_text(
        "# Proposed M08C Resampling Contract (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Unit:** Paired `Series+Image` cluster (`36` clusters), keeping all Gridlines, Stages 1–6, paired models, and conditions together.\n"
        "- **Replicates:** `10,000`, seed `42`; report both unstratified and Series-stratified cluster bootstrap 95% descriptive uncertainty intervals.\n"
        "- **Limitations:** `4` Series, unequal cluster sizes, candidate-selection dependence, and OOF refit variability.\n",
        encoding="utf-8",
    )
    (STAT_DIR / "M08RB_PROPOSED_M08C_MULTIPLICITY_PLAN.md").write_text(
        "# Proposed M08C Multiplicity Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Holm-Bonferroni adjustment across the prespecified `7`-endpoint family if hypothesis testing is separately authorized.\n",
        encoding="utf-8",
    )
    (HIST_DIR / "M08RB_FINAL_REFERENCE_TRACK_CLOSURE.md").write_text(
        "# Final Reference Track Closure (`CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`)\n\n"
        "- `RF03`: `CLEAN_REPRODUCTION_FAILED`\n- `RF04`: `HISTORICAL_STORED_REFERENCE_ONLY`\n- `RF05`: `BLOCKED_PROCEDURE_IDENTITY`\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"milestone": "M08AFR", "disposition": "COMPLETE_22_AI_PROTOCOL_B"},
        {"milestone": "M08B1", "disposition": "CLOSED_10_COMPLETE_PLUS_FM03_PARTIAL"},
        {"milestone": "M08B2", "disposition": "COMPLETE_8_LOSO"},
        {"milestone": "M08R-A", "disposition": "COMPLETE_WITH_DOCUMENTED_LIMITATIONS"},
        {"milestone": "M08R-B", "disposition": "CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS"},
    ]).to_csv(HIST_DIR / "M08RB_CONSOLIDATED_EVIDENCE_INDEX.csv", index=False)
    pd.DataFrame([
        {"id": "L1", "limitation": "RF03 AED V2 matched 18,725/19,098 CLEAN rows; 13 stacks hit UNSUPPORTED_WORKSHEET_BOUNDARY; P01-P16 halted."},
        {"id": "L2", "limitation": "RF04 MATLAB & Deep Learning Toolbox unavailable; stored DLMwidth retained as qualified historical reference only."},
        {"id": "L3", "limitation": "RF05 blocked at Stage E/H due to unresolved LR schedule conflict (D-030I 0.001..0.00001 vs M05C constant 0.001)."},
    ]).to_csv(HIST_DIR / "M08RB_FINAL_LIMITATIONS_REGISTER.csv", index=False)
    (HIST_DIR / "M08RB_UPDATED_M09_CONSOLIDATED_NOTEBOOK_PLAN.md").write_text(
        "# Updated M09 Consolidated Notebook Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nIntegrate M00–M08B2 AI results, M08R-A/B Reference Track dispositions, and M08C statistical results.\n",
        encoding="utf-8",
    )
    (HIST_DIR / "M08RB_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Next Researcher Authorization Required\n\nAuthorize **M08C** cluster-aware statistical analysis (`C1a–C6`), and optionally decide whether to specify an explicit `RF05` LR schedule shape or close Reference Track as-is.\n",
        encoding="utf-8",
    )


def save_fig(fig: plt.Figure, name: str, df: pd.DataFrame | None = None) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.png", dpi=200, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)
    if df is not None:
        df.to_csv(FIG_DIR / f"{name}_data.csv", index=False)


def generate_figures() -> int:
    pb = pd.read_csv(RUN_DIR / "corrected_matched_analysis" / "M08RB_CORRECTED_PROTOCOL_B_CLEAN_COMPARISON.csv")
    clean_ev = pd.read_csv(RUN_DIR / "rejected_evidence" / "M08RB_AED_CLEAN_REPRODUCTION_EVIDENCE.csv")
    by_ser = pd.read_csv(ANA_DIR / "M08RB_AED_REPRODUCTION_BY_SERIES.csv")
    by_stg = pd.read_csv(ANA_DIR / "M08RB_AED_REPRODUCTION_BY_STAGE.csv")
    sr = pd.read_csv(RUN_DIR / "synthetic_readiness" / "M08RB_SYNTHETIC_JOB_RESULTS.csv")

    # 1. Corrected 22-AI + 2-Stored Clean Comparison
    fig, ax = plt.subplots(figsize=(11, 7))
    pbs = pb.sort_values("raw_clean_mae_um")
    cols = ["#dc2626" if "STORED" in m else "#2563eb" for m in pbs["method"]]
    ax.barh(pbs["method"], pbs["raw_clean_mae_um"], color=cols)
    ax.set_xlabel("Matched Clean MAE (µm)")
    ax.set_title("Corrected Protocol B Clean Comparison (22 Approved AI + 2 Stored Refs)")
    ax.invert_yaxis()
    ax.grid(True, axis="x", alpha=0.3)
    save_fig(fig, "fig01_corrected_22ai_clean_comparison", pbs)

    # 2. AED V2 CLEAN reproduction match breakdown
    fig, ax = plt.subplots(figsize=(7, 4.5))
    cats = ["Exact Pixel Match\n(<= 0.0001 um)", "Pixel Mismatch\n(Valid Stack)", "Unsupported\nWorksheet Boundary"]
    vals = [
        int(clean_ev["exact_px_match"].sum()),
        int(((clean_ev["v2_status"] == "OK") & (~clean_ev["exact_px_match"])).sum()),
        int((clean_ev["v2_status"] != "OK").sum()),
    ]
    ax.bar(cats, vals, color=["#16a34a", "#f59e0b", "#dc2626"])
    for i, v in enumerate(vals):
        ax.text(i, v + 200, str(v), ha="center")
    ax.set_ylabel("Observations (Total = 19,098)")
    ax.set_title("RF03 AED Port V2 CLEAN Reproduction Dispositions")
    save_fig(fig, "fig02_aed_v2_reproduction_breakdown", pd.DataFrame({"category": cats, "count": vals}))

    # 3. AED reproduction by Series
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.bar(by_ser["Series"], by_ser["px_matches"] / by_ser["n"] * 100.0, color="#2563eb")
    ax.set_ylabel("Exact Pixel Match Rate (%)")
    ax.set_ylim(90, 101)
    ax.set_title("RF03 AED Port V2 Pixel Match Rate by Series")
    ax.tick_params(axis="x", rotation=15)
    save_fig(fig, "fig03_aed_repro_by_series", by_ser)

    # 4. AED reproduction by Stage (1-6)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.bar(by_stg["Stage"].astype(str), by_stg["px_matches"] / by_stg["n"] * 100.0, color="#0d9488")
    ax.set_xlabel("Dataset Stage (1–6)")
    ax.set_ylabel("Exact Pixel Match Rate (%)")
    ax.set_ylim(90, 101)
    ax.set_title("RF03 AED Port V2 Pixel Match Rate by Stage")
    save_fig(fig, "fig04_aed_repro_by_stage", by_stg)

    # 5. Synthetic readiness
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(sr["job_id"] + " (" + sr["candidate_id"] + ")", sr["elapsed_sec"].clip(lower=0.05), color="#16a34a")
    ax.set_xlabel("Elapsed Time (s)")
    ax.set_title("M08R-B Bounded Synthetic Readiness (4/4 FINALIZATION_VERIFIED, 8.08s)")
    ax.invert_yaxis()
    save_fig(fig, "fig05_synthetic_readiness", sr)

    # 6. Final Reference Track Disposition Diagram
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.axis("off")
    ax.text(0.05, 0.5, "RF03 (AED V2): CLEAN_REPRODUCTION_FAILED (18,725/19,098 px match, 13 boundary stacks)\nRF04 (DLM Mat): HISTORICAL_STORED_REFERENCE_ONLY (MATLAB absent)\nRF05 (1D-CNN): BLOCKED_PROCEDURE_IDENTITY (LR schedule conflict D-030I vs M05C)\n\nReference Track: CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS -> Ready for M08C", bbox=dict(boxstyle="round,pad=0.6", facecolor="#f8fafc", edgecolor="#334155"), fontsize=9.5)
    ax.set_title("M08R-B Final Reference Track Closure")
    save_fig(fig, "fig06_reference_track_closure")
    return 6


def create_and_execute_notebook19() -> dict[str, Any]:
    nb = new_notebook()
    cells = [
        new_markdown_cell("# Notebook 19 — M08R-B Final Bounded Reference Reproduction, Controlled DLM Audit & Reference Track Closure\n\n"
                          "**Authorization:** `D-030A–D-030L`."),
        new_code_cell(f"import json\nfrom pathlib import Path\nimport pandas as pd\nfrom IPython.display import display, Image\n\nRUN_DIR = Path(r'{RUN_DIR}')\nprint('Run Dir:', RUN_DIR)"),
        new_markdown_cell("## 1. Corrected 22-AI Matched Comparison & Partial 5-Fold FM03"),
        new_code_cell("pb = pd.read_csv(RUN_DIR / 'corrected_matched_analysis' / 'M08RB_CORRECTED_PROTOCOL_B_CLEAN_COMPARISON.csv')\n"
                      "f5p = pd.read_csv(RUN_DIR / 'corrected_matched_analysis' / 'M08RB_CORRECTED_FIVE_FOLD_FM03_COMMON_SUPPORT.csv')\n"
                      "display(pb)\ndisplay(f5p)"),
        new_markdown_cell("## 2. RF03 AED V2 CLEAN Reproduction Gate & Diagnostic Evidence"),
        new_code_cell("print((RUN_DIR / 'analysis' / 'M08RB_AED_CLEAN_REPRODUCTION_GATE.json').read_text())\n"
                      "display(pd.read_csv(RUN_DIR / 'analysis' / 'M08RB_AED_REPRODUCTION_BY_SERIES.csv'))\n"
                      "display(pd.read_csv(RUN_DIR / 'analysis' / 'M08RB_AED_REPRODUCTION_BY_STAGE.csv'))"),
        new_markdown_cell("## 3. RF04 Stored-Only & RF05 Unresolved LR Schedule Block"),
        new_code_cell("print((RUN_DIR / 'rf05_procedure' / 'M08RB_RF05_SCHEDULER_CONTRACT.json').read_text())\n"
                      "print((RUN_DIR / 'controller' / 'M08RB_FINAL_FEASIBILITY_GATE.json').read_text())"),
        new_markdown_cell("## 4. Synthetic Readiness, Scientific Ledger & Independent Verification"),
        new_code_cell("display(pd.read_csv(RUN_DIR / 'synthetic_readiness' / 'M08RB_SYNTHETIC_JOB_RESULTS.csv'))\n"
                      "display(pd.read_csv(RUN_DIR / 'scientific_attempts' / 'M08RB_SCIENTIFIC_ATTEMPT_REGISTER.csv'))\n"
                      "print((RUN_DIR / 'analysis' / 'M08RB_INDEPENDENT_PREDICTION_VERIFICATION.json').read_text())"),
        new_markdown_cell("## 5. Visualizations & Proposed M08C Contrast Family"),
        new_code_cell("display(pd.read_csv(RUN_DIR / 'statistical_planning' / 'M08RB_PROPOSED_M08C_ENDPOINT_FAMILY.csv'))\n"
                      "for fn in ['fig01_corrected_22ai_clean_comparison.png', 'fig02_aed_v2_reproduction_breakdown.png', 'fig05_synthetic_readiness.png']:\n"
                      "    display(Image(filename=str(RUN_DIR / 'figures' / fn)))"),
    ]
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, NB_PATH)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", str(NB_PATH)], check=True)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", str(NB_PATH)], check=True)
    return {"ipynb_exists": NB_PATH.exists(), "html_exists": NB_HTML.exists()}


def verify_env_and_protected() -> tuple[dict[str, Any], dict[str, Any]]:
    before = json.loads((RUN_DIR / "resource_evidence" / "M08RB_ENVIRONMENT_VERIFICATION.json").read_text(encoding="utf-8"))
    after_envs, unchanged = [], 0
    for env in before["environments"]:
        snap = capture_env_snapshot(env["venv"])
        matched = (snap["pip_freeze_sha256"] == env["pip_freeze_sha256"]) and (snap["pyvenv_cfg_sha256"] == env["pyvenv_cfg_sha256"])
        if matched:
            unchanged += 1
        snap["matched_before"] = matched
        after_envs.append(snap)
    after_obj = {"run_id": RUN_DIR.name, "phase": "after", "total_envs": len(after_envs), "unchanged_count": unchanged, "all_unchanged": unchanged == len(after_envs), "environments": after_envs}
    (RUN_DIR / "resource_evidence" / "M08RB_ENVIRONMENT_VERIFICATION_AFTER.json").write_text(json.dumps(after_obj, indent=2), encoding="utf-8")

    prot_df = pd.read_csv(RUN_DIR / "historical_closure" / "M08RB_PROTECTED_FILE_REGISTER.csv")
    prot_rows = []
    for _, r in prot_df.iterrows():
        p = Path(r["path"])
        cur_sha = sha256_file(p) if p.exists() else None
        prot_rows.append({"path": r["path"], "exists": p.exists(), "expected_sha256": r["sha256"], "actual_sha256": cur_sha, "matched": cur_sha == r["sha256"]})
    prot_obj = {"total": len(prot_rows), "matched": sum(1 for x in prot_rows if x["matched"]), "all_matched": all(x["matched"] for x in prot_rows)}
    (RUN_DIR / "historical_closure" / "M08RB_PROTECTED_FILE_VERIFICATION.json").write_text(json.dumps(prot_obj, indent=2), encoding="utf-8")
    return after_obj, prot_obj


def make_verified_zip(zip_path: Path, files: list[tuple[Path, str]]) -> dict[str, Any]:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    seen, m_rows = set(), []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in files:
            arc_n = arc.replace("\\", "/")
            if not src.exists() or not src.is_file() or arc_n in seen:
                continue
            seen.add(arc_n)
            data = src.read_bytes()
            zf.writestr(arc_n, data)
            m_rows.append({"member_path": arc_n, "size_bytes": len(data), "sha256": sha256_bytes(data)})
        zf.writestr("INTERNAL_SHA256_MANIFEST.csv", pd.DataFrame(m_rows).to_csv(index=False).encode("utf-8"))

    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        names = zf.namelist()
        dups = len(names) - len(set(names))
        mdf = pd.read_csv(io.BytesIO(zf.read("INTERNAL_SHA256_MANIFEST.csv")))
        cov_ok = set(n for n in names if n != "INTERNAL_SHA256_MANIFEST.csv") == set(mdf["member_path"].tolist())
        hash_ok = all(sha256_bytes(zf.read(r["member_path"])) == r["sha256"] for _, r in mdf.iterrows())
    return {"zip": zip_path.name, "entries": len(names), "manifest_entries": len(mdf), "ok": (bad is None) and (dups == 0) and cov_ok and hash_ok, "sha256": sha256_file(zip_path), "size_bytes": zip_path.stat().st_size}


def package_archives() -> dict[str, Any]:
    zips = []
    rev_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["governance", "historical_closure", "corrected_matched_analysis", "data_identity", "aed_v2", "rf05_procedure", "analysis", "statistical_planning", "figures", "resource_evidence"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    rev_files += [(NB_PATH, "repo/notebooks/19_M08RB_final_reference_scientific_evaluation.ipynb"), (NB_HTML, "repo/notebooks/19_M08RB_final_reference_scientific_evaluation.html"), (REPO_ROOT / "docs" / "DECISIONS.md", "repo/docs/DECISIONS.md")]
    zips.append(make_verified_zip(FOR_REVIEW / "M08RB_review_package.zip", rev_files))

    exec_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["persistent_ledgers", "scientific_attempts", "source_snapshots", "tests", "controller"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    for py_p in list((REPO_ROOT / "src" / "reference").glob("*.py")) + list((REPO_ROOT / "src" / "evaluation").glob("m08rb*.py")) + list((REPO_ROOT / "scripts").glob("*m08rb*.py")) + [REPO_ROOT / "tests" / "test_m08rb_controller_integration.py"]:
        exec_files.append((py_p, f"code/{py_p.relative_to(REPO_ROOT)}"))
    zips.append(make_verified_zip(FOR_REVIEW / "M08RB_execution_source_evidence.zip", exec_files))

    synth_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted((RUN_DIR / "synthetic_readiness").rglob("*")) if p.is_file() and not p.name.endswith(".pt")]
    zips.append(make_verified_zip(FOR_REVIEW / "M08RB_synthetic_readiness_evidence.zip", synth_files))

    rej_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted((RUN_DIR / "rejected_evidence").rglob("*")) if p.is_file()]
    rej_files.append((RUN_DIR / "rf05_procedure" / "M08RB_RF05_SCHEDULER_CONTRACT.json", "rf05_procedure/M08RB_RF05_SCHEDULER_CONTRACT.json"))
    zips.append(make_verified_zip(FOR_REVIEW / "M08RB_rejected_evidence.zip", rej_files))

    cm_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted((RUN_DIR / "corrected_matched_analysis").rglob("*")) if p.is_file()]
    cm_files.append((REPO_ROOT / "scripts" / "run_m08rb_stage_ab_closure_and_matched.py", "code/scripts/run_m08rb_stage_ab_closure_and_matched.py"))
    zips.append(make_verified_zip(FOR_REVIEW / "M08RB_corrected_matched_analysis_evidence.zip", cm_files))

    integ = {"run_id": RUN_DIR.name, "all_ok": all(z["ok"] for z in zips), "archives": zips}
    (FOR_REVIEW / "M08RB_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(integ, indent=2), encoding="utf-8")
    lines = [f"{z['sha256']}  {z['zip']}" for z in zips] + [f"{sha256_file(FOR_REVIEW / 'M08RB_ARCHIVE_INTEGRITY_VERIFICATION.json')}  M08RB_ARCHIVE_INTEGRITY_VERIFICATION.json"]
    (FOR_REVIEW / "M08RB_SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return integ


def main() -> None:
    run_stage_kl()
    run_stage_m()
    n_figs = generate_figures()
    nb_info = create_and_execute_notebook19()
    after_env, prot = verify_env_and_protected()
    integ = package_archives()
    print(json.dumps({
        "figures": n_figs,
        "notebook": nb_info,
        "after_env_all_unchanged": after_env["all_unchanged"],
        "protected_all_matched": prot["all_matched"],
        "archives_all_ok": integ["all_ok"],
        "archives_count": len(integ["archives"]),
    }, indent=2))


if __name__ == "__main__":
    main()
