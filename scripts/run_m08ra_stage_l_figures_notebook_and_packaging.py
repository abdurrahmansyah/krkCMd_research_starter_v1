"""Run 31 (M08R-A) Stage L:
15 PNG+SVG figures (+ figure data), Notebook 18 executed on krkcmd-research-newpc + HTML,
after-env & protected-file verification, and verified ZIP packaging with INTERNAL_SHA256_MANIFEST.csv.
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

RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RA_RUN.txt").read_text(encoding="utf-8").strip())
FIG_DIR = RUN_DIR / "figures"
STORED_DIR = RUN_DIR / "stored_reference_analysis"
SYNTH_DIR = RUN_DIR / "synthetic_readiness"
NB_PATH = REPO_ROOT / "notebooks" / "18_M08RA_original_reference_provenance_and_readiness.ipynb"
NB_HTML = REPO_ROOT / "notebooks" / "18_M08RA_original_reference_provenance_and_readiness.html"
FOR_REVIEW = REPO_ROOT / "for_review"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save_fig(fig: plt.Figure, name: str, data_df: pd.DataFrame | None = None) -> dict[str, str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png_p = FIG_DIR / f"{name}.png"
    svg_p = FIG_DIR / f"{name}.svg"
    fig.savefig(png_p, dpi=200, bbox_inches="tight")
    fig.savefig(svg_p, bbox_inches="tight")
    plt.close(fig)
    if data_df is not None:
        data_df.to_csv(FIG_DIR / f"{name}_data.csv", index=False)
    return {"png": str(png_p.relative_to(RUN_DIR)), "svg": str(svg_p.relative_to(RUN_DIR))}


def generate_figures() -> list[dict[str, str]]:
    obs = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_OBSERVATION_REGISTER.csv")
    pooled = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_POOLED_RAW_METRICS.csv")
    per_s = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_PER_SERIES_METRICS.csv")
    zp = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_ZERO_POSITIVE_METRICS.csv")
    tol = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_TOLERANCE_METRICS.csv")
    ag = pd.read_csv(STORED_DIR / "M08RA_STORED_REFERENCE_AGREEMENT_METRICS.csv")
    pb = pd.read_csv(STORED_DIR / "M08RA_MATCHED_PROTOCOL_B_CLEAN_COMPARISON.csv")
    f5 = pd.read_csv(STORED_DIR / "M08RA_MATCHED_FIVE_FOLD_CLEAN_COMPARISON.csv")
    loso = pd.read_csv(STORED_DIR / "M08RA_MATCHED_LOSO_CLEAN_COMPARISON.csv")
    sr = pd.read_csv(SYNTH_DIR / "M08RA_SYNTHETIC_JOB_RESULTS.csv")

    figs: list[dict[str, str]] = []

    # 1. Taxonomy diagram
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.axis("off")
    boxes = [
        (0.05, 0.55, "RF03: Original AED\n(VBA macro, k=6 stack)\nPort: SOURCE_CONFORMANT"),
        (0.37, 0.55, "RF04: Original Pretrained DLM\n(MATLAB krknet.mat)\nBLOCKED_MATLAB_RUNTIME"),
        (0.69, 0.55, "RF05: Retrained 1D-CNN\n(PyTorch 15-layer, 70,113 p)\nSYNTHETIC_READY"),
        (0.20, 0.12, "Stored References (Category A)\nAEDwidth & DLMwidth (19,098 rows)\nHistorical / Overlap Qualified"),
        (0.60, 0.12, "AI Benchmark (Category E)\n3F (22), 5F (10+FM03), LOSO (8)\nLeakage-Free Grouped OOF"),
    ]
    for x, y, txt in boxes:
        ax.text(x, y, txt, bbox=dict(boxstyle="round,pad=0.5", facecolor="#f1f5f9", edgecolor="#334155"), fontsize=8.5, va="center")
    ax.set_title("M08R-A Reference Method Taxonomy & Evidence Categories")
    figs.append(save_fig(fig, "fig01_reference_taxonomy"))

    # 2. Original source & artifact provenance diagram
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.axis("off")
    ax.text(0.05, 0.65, "Zenodo 14568863 / krkCMd_scripts.zip (CC BY 4.0)\n- CrackWidthAED_VBA.txt (11,414 B)\n- CrackWidthDLM_Matlab.m (956 B)\n- Crack_Multi_Intersection_ROI_ImagJ.txt (3,665 B)\n- krknet.mat (267,805 B, Dec 27 2024)", bbox=dict(boxstyle="round", facecolor="#ecfeff", edgecolor="#0e7490"), fontsize=8.5)
    ax.text(0.58, 0.65, "krkCMd_table.csv (19,098 x 510)\n- x1..x501 (0-255 brightness)\n- MANwidth (um, 100% 3.96875 px grid)\n- AEDwidth (um, 100% 3.96875 px grid)\n- DLMwidth (um, continuous single)", bbox=dict(boxstyle="round", facecolor="#fefce8", edgecolor="#a16207"), fontsize=8.5)
    ax.set_title("M08R-A Verified Original Source & Dataset Provenance")
    figs.append(save_fig(fig, "fig02_source_provenance"))

    # 3. Distributions
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.hist(obs["MANwidth_um"], bins=40, alpha=0.5, label="MANwidth (µm)")
    ax.hist(obs["AEDwidth_raw_um"], bins=40, alpha=0.5, label="AEDwidth (µm)")
    ax.hist(obs["DLMwidth_raw_um"], bins=40, alpha=0.5, label="DLMwidth (µm)")
    ax.set_xlabel("Crack Width (µm)")
    ax.set_ylabel("Count")
    ax.set_title("Distributions of MANwidth, Stored AEDwidth & Stored DLMwidth (N=19,098)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    figs.append(save_fig(fig, "fig03_width_distributions", obs[["MANwidth_um", "AEDwidth_raw_um", "DLMwidth_raw_um"]].describe()))

    # 4. Stored reference Clean MAE & RMSE
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    x = np.arange(len(pooled))
    ax.bar(x - 0.18, pooled["mae_um"], width=0.36, label="MAE (µm)")
    ax.bar(x + 0.18, pooled["rmse_um"], width=0.36, label="RMSE (µm)")
    ax.set_xticks(x)
    ax.set_xticklabels(pooled["reference_id"])
    ax.set_ylabel("Error (µm)")
    ax.set_title("Stored Reference Observation-Pooled MAE & RMSE (N=19,098)")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    figs.append(save_fig(fig, "fig04_stored_ref_mae_rmse", pooled))

    # 5. Per-Series MAE
    piv_s = per_s.pivot(index="Series", columns="reference_id", values="mae_um")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    piv_s.plot(kind="bar", ax=ax)
    ax.set_ylabel("MAE (µm)")
    ax.set_title("Stored Reference Per-Series Clean MAE (µm)")
    ax.tick_params(axis="x", rotation=15)
    ax.grid(True, axis="y", alpha=0.3)
    figs.append(save_fig(fig, "fig05_per_series_ref_mae", per_s))

    # 6. Zero vs Positive width
    zp_raw = zp[zp["policy"] == "RAW"]
    piv_zp = zp_raw.pivot(index="category", columns="reference_id", values="mae_um")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    piv_zp.plot(kind="bar", ax=ax)
    ax.set_ylabel("MAE (µm)")
    ax.set_title("Stored Reference Zero-Width (4,900) vs Positive-Width (14,198) MAE")
    ax.tick_params(axis="x", rotation=0)
    ax.grid(True, axis="y", alpha=0.3)
    figs.append(save_fig(fig, "fig06_zero_positive_ref_mae", zp_raw))

    # 7. Analytical Tolerance
    tol_raw = tol[tol["policy"] == "RAW"]
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    tols = ["tol_5um", "tol_10um", "tol_20um", "tol_50um"]
    for _, r in tol_raw.iterrows():
        ax.plot([5, 10, 20, 50], [r[t] * 100 for t in tols], marker="o", label=r["reference_id"])
    ax.set_xlabel("Tolerance Threshold (±µm)")
    ax.set_ylabel("Within Tolerance (%)")
    ax.set_title("Stored Reference Analytical Tolerance Curves")
    ax.legend()
    ax.grid(True, alpha=0.3)
    figs.append(save_fig(fig, "fig07_analytical_tolerance", tol_raw))

    # 8. Descriptive Measurement Agreement (Bland-Altman style scatter sample)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    rng = np.random.default_rng(42)
    idx_s = rng.choice(len(obs), size=2500, replace=False)
    for ax_i, col, lbl in [(axes[0], "AEDwidth_raw_um", "RF03_STORED_AEDWIDTH"), (axes[1], "DLMwidth_raw_um", "RF04_STORED_DLMWIDTH")]:
        yt = obs["MANwidth_um"].iloc[idx_s]
        yp = obs[col].iloc[idx_s]
        ax_i.scatter(yt, yp - yt, s=6, alpha=0.35)
        r_ag = ag[ag["reference_id"] == lbl].iloc[0]
        ax_i.axhline(r_ag["mean_difference_ref_minus_man_um"], color="red", linestyle="-", label=f"Mean={r_ag['mean_difference_ref_minus_man_um']:.2f}")
        ax_i.axhline(r_ag["descriptive_loa_lower_um"], color="gray", linestyle="--")
        ax_i.axhline(r_ag["descriptive_loa_upper_um"], color="gray", linestyle="--")
        ax_i.set_xlabel("MANwidth (µm)")
        ax_i.set_ylabel("Ref - MANwidth (µm)")
        ax_i.set_title(f"{lbl} Descriptive Diff (2.5k sample)")
        ax_i.legend(fontsize=8)
        ax_i.grid(True, alpha=0.3)
    figs.append(save_fig(fig, "fig08_descriptive_agreement", ag))

    # 9. Matched Primary Protocol B AI vs Stored Reference Clean MAE
    fig, ax = plt.subplots(figsize=(11, 6.5))
    pb_s = pb.sort_values("raw_clean_mae_um")
    colors = ["#dc2626" if "STORED" in m else "#2563eb" for m in pb_s["method"]]
    ax.barh(pb_s["method"], pb_s["raw_clean_mae_um"], color=colors)
    ax.set_xlabel("Matched Clean MAE (µm)")
    ax.set_title("Protocol B (3-Fold) Accepted AI vs Stored References (Red = Historical/Qualified)")
    ax.invert_yaxis()
    ax.grid(True, axis="x", alpha=0.3)
    figs.append(save_fig(fig, "fig09_matched_protocol_b_clean", pb_s))

    # 10. Reference comparison across protocols (common pipelines)
    common = sorted(set(pb["method"]) & set(f5["method"]) & set(loso["method"]))
    c_df = pd.DataFrame({
        "method": common,
        "3F": [float(pb.loc[pb["method"] == m, "raw_clean_mae_um"].iloc[0]) for m in common],
        "5F": [float(f5.loc[f5["method"] == m, "raw_clean_mae_um"].iloc[0]) for m in common],
        "LOSO": [float(loso.loc[loso["method"] == m, "raw_clean_mae_um"].iloc[0]) for m in common],
    })
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    c_df.set_index("method").plot(kind="bar", ax=ax)
    ax.set_ylabel("Clean MAE (µm)")
    ax.set_title("Matched Clean MAE Across Evaluation Protocols (Stored Refs Constant)")
    ax.tick_params(axis="x", rotation=25)
    ax.grid(True, axis="y", alpha=0.3)
    figs.append(save_fig(fig, "fig10_protocol_comparison", c_df))

    # 11. Original AED Algorithm Diagram
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.axis("off")
    ax.text(0.03, 0.55, "Stage 0 ((i-2) Mod 6 == 0):\n1. Global min brightness (x1..x501)\n2. Expand y_upper / y_lower within accuracy=5\n3. Step=10 outward search for j_upper / j_lower\n4. Width = (y_lower - y_upper + 1) * 3.96875 um", bbox=dict(boxstyle="round", facecolor="#eff6ff", edgecolor="#1d4ed8"), fontsize=8.5)
    ax.text(0.52, 0.55, "Stage 1..5 ((i-2) Mod 6 != 0):\n1. Inherit Stage 0 [j_upper, j_lower]\n2. Count local extrema lpe (half-step=5)\n3. Evaluate 5 CrackWidth0 closure rules\n4. Output 0 um OR inner-valley width", bbox=dict(boxstyle="round", facecolor="#f0fdf4", edgecolor="#15803d"), fontsize=8.5)
    ax.set_title("Original AED Algorithm (CrackWidthAED_VBA.txt, k=6 Temporal Stack)")
    figs.append(save_fig(fig, "fig11_aed_algorithm_diagram"))

    # 12. Original DLM Architecture Diagram
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.axis("off")
    ax.text(0.02, 0.45, "krknet.mat (SeriesNetwork, 15 layers, verified MCOS tokens):\nImageInput(501x1x1, AverageImage) -> [Conv2d 4x1x64 + BN + ReLU + MaxPool 4x1 s=2]\n-> [Conv2d 16x1x32 + BN + ReLU + MaxPool 4x1 s=2] -> [Conv2d 32x1x32 + BN + ReLU]\n-> Dropout(0.2) -> FC(1) -> RegressionOutput (MSE) -> * 3.96875 um/px -> clip >= 0", bbox=dict(boxstyle="round", facecolor="#fff7ed", edgecolor="#c2410c"), fontsize=9)
    ax.set_title("Original Pretrained DLM Architecture (Jakubowski & Tomczak 2024 Table 3 & krknet.mat)")
    figs.append(save_fig(fig, "fig12_dlm_architecture_diagram"))

    # 13. RF04 vs RF05 provenance distinction
    fig, ax = plt.subplots(figsize=(9.5, 3.6))
    ax.axis("off")
    ax.text(0.03, 0.5, "RF04 (Original Pretrained DLM)\n- MATLAB krknet.mat (267,805 B)\n- Fixed pretrained weights (19,098 overlap)\n- Status: BLOCKED_MATLAB_RUNTIME", bbox=dict(boxstyle="round", facecolor="#fef2f2", edgecolor="#b91c1c"), fontsize=9)
    ax.text(0.52, 0.5, "RF05 (Architecture-Based Retrained DLM)\n- PyTorch 15-layer 1D-CNN (70,113 params)\n- Grouped fold-specific retraining\n- Status: SYNTHETIC_READY (M08R-B pending)", bbox=dict(boxstyle="round", facecolor="#f0fdf4", edgecolor="#15803d"), fontsize=9)
    ax.set_title("RF04 vs RF05 Provenance Distinction")
    figs.append(save_fig(fig, "fig13_rf04_vs_rf05"))

    # 14. Synthetic readiness dispositions
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    color_map = {"FINALIZED": "#16a34a", "BLOCKED": "#dc2626", "FAILED": "#991b1b"}
    ax.barh(sr["job_id"] + " (" + sr["candidate_id"] + ")", sr["elapsed_sec"].clip(lower=0.02), color=[color_map.get(s, "#64748b") for s in sr["state"]])
    for idx_r, r in sr.iterrows():
        ax.text(max(r["elapsed_sec"], 0.05) + 0.08, idx_r, f"{r['state']} — {r['disposition']}", va="center", fontsize=8)
    ax.set_xlim(0, 6.2)
    ax.set_xlabel("Elapsed Time (s) [0.02s min bar for sub-ms]")
    ax.set_title("M08R-A Bounded Synthetic Readiness Dispositions (5/5 Jobs, 4.171s Total)")
    ax.invert_yaxis()
    ax.grid(True, axis="x", alpha=0.3)
    figs.append(save_fig(fig, "fig14_synthetic_readiness", sr))

    # 15. Remaining Scientific Roadmap
    fig, ax = plt.subplots(figsize=(9.5, 3.4))
    ax.axis("off")
    ax.text(0.03, 0.5, "M00-M08B2 (CLOSED)\n13,246,128 AI preds  --->  M08R-A (COMPLETE)\nProvenance & Readiness  --->  M08R-B (PROPOSED)\nRF03/RF05 Reference Eval  --->  M08C (PROPOSED)\nCluster-Aware Stats  --->  M09 (DEFERRED)", bbox=dict(boxstyle="round", facecolor="#f8fafc", edgecolor="#475569"), fontsize=9.5)
    ax.set_title("krkCMd Research Roadmap & Authorization Gates")
    figs.append(save_fig(fig, "fig15_roadmap"))

    return figs


def create_and_execute_notebook18() -> dict[str, Any]:
    nb = new_notebook()
    cells = [
        new_markdown_cell("# Notebook 18 — M08R-A Original Reference Provenance Audit, Stored-Reference Descriptive Analysis & Bounded Reproduction Readiness\n\n"
                          "**Authorization:** `D-029A–D-029L` (`AUTHORIZED_BOUNDED_REFERENCE_READINESS`). Zero actual-data reference inference or RF05 training executed."),
        new_code_cell("import json\nfrom pathlib import Path\nimport pandas as pd\nfrom IPython.display import display, Image\n\n"
                      f"RUN_DIR = Path(r'{RUN_DIR}')\n"
                      "STORED = RUN_DIR / 'stored_reference_analysis'\n"
                      "SYNTH = RUN_DIR / 'synthetic_readiness'\n"
                      "PROV = RUN_DIR / 'reference_inventory'\n"
                      "FIG_DIR = RUN_DIR / 'figures'\n"
                      "print('Run Dir:', RUN_DIR)"),
        new_markdown_cell("## 1. Run 30 Closure & Historical Benchmark Summary\nAccepted: `8/8` LOSO pipelines (`2,597,328` rows), `22/22` Protocol B (`7,142,652` rows), `10/12 + FM03` 5-fold (`3,506,148` rows) = `13,246,128` total AI prediction records."),
        new_markdown_cell("## 2. Original Source & Dataset Identity (`19,098` observations)"),
        new_code_cell("display(pd.read_csv(PROV / 'M08RA_ORIGINAL_SOURCE_INVENTORY.csv'))\n"
                      "print(json.loads((STORED / 'M08RA_DATASET_IDENTITY_VERIFICATION.json').read_text()))\n"
                      "print(json.loads((STORED / 'M08RA_STORED_REFERENCE_INTEGRITY.json').read_text()))"),
        new_markdown_cell("## 3. Stored-Reference Descriptive Results (`AEDwidth` & `DLMwidth`)"),
        new_code_cell("display(pd.read_csv(STORED / 'M08RA_STORED_REFERENCE_POOLED_RAW_METRICS.csv'))\n"
                      "display(pd.read_csv(STORED / 'M08RA_STORED_REFERENCE_SERIES_BALANCED_METRICS.csv'))\n"
                      "display(pd.read_csv(STORED / 'M08RA_STORED_REFERENCE_PER_SERIES_METRICS.csv'))\n"
                      "display(pd.read_csv(STORED / 'M08RA_STORED_REFERENCE_ZERO_POSITIVE_METRICS.csv'))\n"
                      "display(pd.read_csv(STORED / 'M08RA_STORED_REFERENCE_AGREEMENT_METRICS.csv'))\n"
                      "print('Independent verification:', (STORED / 'M08RA_INDEPENDENT_METRIC_VERIFICATION.json').read_text())"),
        new_markdown_cell("## 4. Matched CLEAN AI Comparisons (Protocol B 3-Fold, 5-Fold, LOSO)"),
        new_code_cell("display(pd.read_csv(STORED / 'M08RA_MATCHED_PROTOCOL_B_CLEAN_COMPARISON.csv').head(12))\n"
                      "display(pd.read_csv(STORED / 'M08RA_MATCHED_FIVE_FOLD_CLEAN_COMPARISON.csv'))\n"
                      "display(pd.read_csv(STORED / 'M08RA_MATCHED_LOSO_CLEAN_COMPARISON.csv'))"),
        new_markdown_cell("## 5. Original AED, DLM (`krknet.mat`), & RF05 Provenance + Bounded Synthetic Readiness"),
        new_code_cell("display(pd.read_csv(PROV / 'M08RA_REFERENCE_PROVENANCE_MATRIX.csv'))\n"
                      "print((RUN_DIR / 'original_dlm' / 'M08RA_MATLAB_RUNTIME_COMPATIBILITY.json').read_text())\n"
                      "display(pd.read_csv(SYNTH / 'M08RA_SYNTHETIC_JOB_RESULTS.csv'))\n"
                      "print((SYNTH / 'M08RA_SYNTHETIC_BUDGET_RECONCILIATION.json').read_text())"),
        new_markdown_cell("## 6. Visualizations"),
        new_code_cell("for name in ['fig03_width_distributions.png', 'fig04_stored_ref_mae_rmse.png', 'fig06_zero_positive_ref_mae.png', 'fig09_matched_protocol_b_clean.png', 'fig14_synthetic_readiness.png']:\n"
                      "    display(Image(filename=str(FIG_DIR / name)))"),
    ]
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, NB_PATH)

    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", str(NB_PATH)], check=True)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", str(NB_PATH)], check=True)
    return {"ipynb": str(NB_PATH), "html": str(NB_HTML), "ipynb_exists": NB_PATH.exists(), "html_exists": NB_HTML.exists()}


def verify_env_and_protected() -> tuple[dict[str, Any], dict[str, Any]]:
    before = json.loads((RUN_DIR / "resource_evidence" / "M08RA_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))
    after_envs = []
    unchanged = 0
    for env in before["environments"]:
        snap = capture_env_snapshot(env["venv"])
        matched = (snap["pip_freeze_sha256"] == env["pip_freeze_sha256"]) and (snap["pyvenv_cfg_sha256"] == env["pyvenv_cfg_sha256"])
        if matched:
            unchanged += 1
        snap["matched_before"] = matched
        after_envs.append(snap)
    after_obj = {"run_id": before["run_id"], "total_envs": len(after_envs), "unchanged_count": unchanged, "all_unchanged": unchanged == len(after_envs), "environments": after_envs}
    (RUN_DIR / "resource_evidence" / "M08RA_AFTER_ENV_INTEGRITY.json").write_text(json.dumps(after_obj, indent=2), encoding="utf-8")

    prot_df = pd.read_csv(RUN_DIR / "historical_closure" / "M08RA_PROTECTED_FILE_REGISTER.csv")
    prot_rows = []
    for _, r in prot_df.iterrows():
        p = Path(r["path"])
        cur_sha = sha256_file(p) if p.exists() else None
        prot_rows.append({"path": r["path"], "exists": p.exists(), "expected_sha256": r["sha256"], "actual_sha256": cur_sha, "matched": cur_sha == r["sha256"]})
    prot_obj = {"total_protected": len(prot_rows), "matched_count": sum(1 for x in prot_rows if x["matched"]), "all_matched": all(x["matched"] for x in prot_rows), "files": prot_rows}
    (RUN_DIR / "historical_closure" / "M08RA_PROTECTED_FILE_VERIFICATION.json").write_text(json.dumps(prot_obj, indent=2), encoding="utf-8")
    return after_obj, prot_obj


def make_verified_zip(zip_path: Path, files: list[tuple[Path, str]]) -> dict[str, Any]:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    manifest_rows = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in files:
            arc_norm = arc.replace("\\", "/")
            if not src.exists() or not src.is_file() or arc_norm in seen:
                continue
            seen.add(arc_norm)
            data = src.read_bytes()
            zf.writestr(arc_norm, data)
            manifest_rows.append({"member_path": arc_norm, "size_bytes": len(data), "sha256": sha256_bytes(data)})
        manifest_csv = pd.DataFrame(manifest_rows).to_csv(index=False).encode("utf-8")
        zf.writestr("INTERNAL_SHA256_MANIFEST.csv", manifest_csv)

    # Reopen and independently verify CRC, no duplicates, and exact member hashes
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        names = zf.namelist()
        dup_count = len(names) - len(set(names))
        m_df = pd.read_csv(io.BytesIO(zf.read("INTERNAL_SHA256_MANIFEST.csv")))
        non_manifest = [n for n in names if n != "INTERNAL_SHA256_MANIFEST.csv"]
        exact_cov = set(non_manifest) == set(m_df["member_path"].tolist())
        hash_ok = True
        for _, r in m_df.iterrows():
            if sha256_bytes(zf.read(r["member_path"])) != r["sha256"]:
                hash_ok = False
                break

    return {
        "zip": zip_path.name,
        "entries": len(names),
        "manifest_entries": len(m_df),
        "bad_entry": bad,
        "duplicate_paths": dup_count,
        "exact_manifest_coverage": exact_cov,
        "member_hashes_verified": hash_ok,
        "ok": (bad is None) and (dup_count == 0) and exact_cov and hash_ok,
        "sha256": sha256_file(zip_path),
        "size_bytes": zip_path.stat().st_size,
    }


def package_archives() -> dict[str, Any]:
    FOR_REVIEW.mkdir(parents=True, exist_ok=True)
    zips_info: list[dict[str, Any]] = []

    # 1. Review package
    rev_files = []
    for sub in ["governance", "historical_closure", "reference_inventory", "original_aed", "original_dlm", "rf05_architecture_audit", "prospective_contracts", "future_planning", "consolidated_analysis_planning", "figures", "resource_evidence"]:
        for p in sorted((RUN_DIR / sub).rglob("*")):
            if p.is_file():
                rev_files.append((p, str(p.relative_to(RUN_DIR))))
    for extra in [NB_PATH, NB_HTML, REPO_ROOT / "docs" / "DECISIONS.md"]:
        if extra.exists():
            rev_files.append((extra, f"repo/{extra.relative_to(REPO_ROOT)}"))
    zips_info.append(make_verified_zip(FOR_REVIEW / "M08RA_review_package.zip", rev_files))

    # 2. Reference provenance evidence (exclude large krknet.mat weights per Section 89; include text scripts & metadata)
    prov_files = []
    for sub in ["reference_inventory", "original_aed", "original_dlm", "rf05_architecture_audit", "historical_closure"]:
        for p in sorted((RUN_DIR / sub).rglob("*")):
            if p.is_file():
                prov_files.append((p, str(p.relative_to(RUN_DIR))))
    for txt_p in [
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "Crack_Multi_Intersection_ROI_ImagJ.txt",
    ]:
        if txt_p.exists():
            prov_files.append((txt_p, f"original_sources/{txt_p.name}"))
    zips_info.append(make_verified_zip(FOR_REVIEW / "M08RA_reference_provenance_evidence.zip", prov_files))

    # 3. Stored reference evidence
    stored_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted(STORED_DIR.rglob("*")) if p.is_file()]
    stored_files.append((REPO_ROOT / "scripts" / "run_m08ra_stage_cd_stored_ref_and_matched.py", "code/scripts/run_m08ra_stage_cd_stored_ref_and_matched.py"))
    zips_info.append(make_verified_zip(FOR_REVIEW / "M08RA_stored_reference_evidence.zip", stored_files))

    # 4. Synthetic readiness and execution evidence (actual Python source bytes included)
    synth_files = []
    for sub in ["synthetic_readiness", "persistent_ledger", "tests", "adapters", "source_snapshots", "resource_evidence"]:
        for p in sorted((RUN_DIR / sub).rglob("*")):
            if p.is_file() and not p.name.endswith(".pt"):
                synth_files.append((p, str(p.relative_to(RUN_DIR))))
    for py_p in list((REPO_ROOT / "src" / "reference").glob("*.py")) + list((REPO_ROOT / "scripts").glob("*m08ra*.py")) + [REPO_ROOT / "tests" / "test_m08ra_reference_readiness.py"]:
        if py_p.is_file():
            synth_files.append((py_p, f"code/{py_p.relative_to(REPO_ROOT)}"))
    zips_info.append(make_verified_zip(FOR_REVIEW / "M08RA_synthetic_readiness_evidence.zip", synth_files))

    # 5. Rejected / blocked evidence
    rej_files = [
        (SYNTH_DIR / "M08RA_SYNTHETIC_JOB_RESULTS.csv", "synthetic_readiness/M08RA_SYNTHETIC_JOB_RESULTS.csv"),
        (RUN_DIR / "original_dlm" / "M08RA_MATLAB_RUNTIME_COMPATIBILITY.json", "original_dlm/M08RA_MATLAB_RUNTIME_COMPATIBILITY.json"),
        (RUN_DIR / "reference_inventory" / "M08RA_REFERENCE_LIMITATIONS_REGISTER.csv", "reference_inventory/M08RA_REFERENCE_LIMITATIONS_REGISTER.csv"),
    ]
    zips_info.append(make_verified_zip(FOR_REVIEW / "M08RA_rejected_evidence.zip", rej_files))

    integ = {"run_id": RUN_DIR.name, "all_ok": all(z["ok"] for z in zips_info), "archives": zips_info}
    (FOR_REVIEW / "M08RA_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(integ, indent=2), encoding="utf-8")
    sha_lines = [f"{z['sha256']}  {z['zip']}" for z in zips_info]
    sha_lines.append(f"{sha256_file(FOR_REVIEW / 'M08RA_ARCHIVE_INTEGRITY_VERIFICATION.json')}  M08RA_ARCHIVE_INTEGRITY_VERIFICATION.json")
    (FOR_REVIEW / "M08RA_SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    return integ


def main() -> None:
    figs = generate_figures()
    nb_info = create_and_execute_notebook18()
    after_env, prot = verify_env_and_protected()
    integ = package_archives()
    print(json.dumps({
        "figures_count": len(figs),
        "notebook": nb_info,
        "after_env_all_unchanged": after_env["all_unchanged"],
        "protected_all_matched": prot["all_matched"],
        "archives_all_ok": integ["all_ok"],
        "archives_count": len(integ["archives"]),
    }, indent=2))


if __name__ == "__main__":
    main()
