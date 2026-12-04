"""Run 33 (M08C) Stages K, L, M, N:
Descriptive per-Series, per-image, and cross-protocol sensitivity; scientific report;
15 PNG+SVG figures; substantive replay Notebook 20 (krkcmd-research-newpc + HTML);
M09 planning-only docs; env/protected verification; and verified ZIP packaging.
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
from src.evaluation.m08c_cluster_statistics import ENDPOINT_IDS, evaluate_endpoints_from_multiplicity

RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08C_RUN.txt").read_text(encoding="utf-8").strip())
IN_DIR = RUN_DIR / "statistical_inputs"
SENS_DIR = RUN_DIR / "descriptive_sensitivity"
INTERP_DIR = RUN_DIR / "scientific_interpretation"
M09_DIR = RUN_DIR / "m09_planning"
FIG_DIR = RUN_DIR / "figures"
FOR_REVIEW = REPO_ROOT / "for_review"
NB_PATH = REPO_ROOT / "notebooks" / "20_M08C_cluster_aware_statistical_analysis.ipynb"
NB_HTML = REPO_ROOT / "notebooks" / "20_M08C_cluster_aware_statistical_analysis.html"

CONDITIONS_17 = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_stage_k_descriptive_sensitivity() -> None:
    clusters = pd.read_csv(RUN_DIR / "evidence_identity" / "M08C_CLUSTER_REGISTER.csv").sort_values("cluster_index")
    ss_npz = np.load(IN_DIR / "M08C_CLUSTER_SUFFICIENT_STATISTICS.npz")
    zw_npz = np.load(IN_DIR / "M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz")
    S, N = ss_npz["S"], ss_npz["N"]
    S_zero, N_zero = zw_npz["S_zero"], zw_npz["N_zero"]
    G = len(clusters)

    # Per-Series effects
    per_ser_rows = []
    for ser, g in clusters.groupby("Series"):
        w = np.zeros((1, G), dtype=np.float64)
        w[0, g["cluster_index"].to_numpy()] = 1.0
        res = evaluate_endpoints_from_multiplicity(w, S, N, S_zero, N_zero)
        for eid in ENDPOINT_IDS:
            eff, oa, ob = float(res["effects"][eid][0][0]), float(res["effects"][eid][1][0]), float(res["effects"][eid][2][0])
            per_ser_rows.append({
                "Series": ser, "n_clusters": len(g), "n_obs": int(g["n_obs"].sum()), "n_zw": int(g["n_zero_width"].sum()),
                "endpoint_id": eid, "model_a_um": oa, "model_b_um": ob, "delta_um": eff,
                "e10_worst_cond": CONDITIONS_17[int(res["c4_e10_worst_cond_idx"][0])] if eid == "C4" else "",
                "e07_worst_cond": CONDITIONS_17[int(res["c4_e07_worst_cond_idx"][0])] if eid == "C4" else "",
            })
    per_ser_df = pd.DataFrame(per_ser_rows)
    per_ser_df.to_csv(SENS_DIR / "M08C_PER_SERIES_DESCRIPTIVE_EFFECTS.csv", index=False)

    # Per-Image effects (36 clusters)
    per_img_rows = []
    for _, cr in clusters.iterrows():
        c_i = int(cr["cluster_index"])
        w = np.zeros((1, G), dtype=np.float64)
        w[0, c_i] = 1.0
        res = evaluate_endpoints_from_multiplicity(w, S, N, S_zero, N_zero)
        for eid in ENDPOINT_IDS:
            is_v = bool(res["valid"][eid][0])
            per_img_rows.append({
                "cluster_index": c_i, "Series": cr["Series"], "Image": int(cr["Image"]), "n_obs": int(cr["n_obs"]), "n_zw": int(cr["n_zero_width"]),
                "endpoint_id": eid, "valid": is_v,
                "model_a_um": float(res["effects"][eid][1][0]) if is_v else np.nan,
                "model_b_um": float(res["effects"][eid][2][0]) if is_v else np.nan,
                "delta_um": float(res["effects"][eid][0][0]) if is_v else np.nan,
            })
    per_img_df = pd.DataFrame(per_img_rows)
    per_img_df.to_csv(SENS_DIR / "M08C_PER_IMAGE_DESCRIPTIVE_EFFECTS.csv", index=False)

    # Descriptive direction consistency
    cons_rows = []
    for eid in ENDPOINT_IDS:
        sub_s = per_ser_df[per_ser_df["endpoint_id"] == eid]
        sub_i = per_img_df[(per_img_df["endpoint_id"] == eid) & (per_img_df["valid"])]
        cons_rows.append({
            "endpoint_id": eid,
            "series_neg": int((sub_s["delta_um"] < 0).sum()),
            "series_pos": int((sub_s["delta_um"] > 0).sum()),
            "series_zero": int((sub_s["delta_um"] == 0).sum()),
            "valid_images": len(sub_i),
            "images_favoring_a": int((sub_i["delta_um"] < 0).sum()),
            "images_favoring_b": int((sub_i["delta_um"] > 0).sum()),
            "image_min_delta_um": float(sub_i["delta_um"].min()),
            "image_median_delta_um": float(sub_i["delta_um"].median()),
            "image_max_delta_um": float(sub_i["delta_um"].max()),
        })
    pd.DataFrame(cons_rows).to_csv(SENS_DIR / "M08C_DESCRIPTIVE_DIRECTION_CONSISTENCY.csv", index=False)

    # Cross-protocol sensitivity: 3F vs 5F vs LOSO
    obs_pts = pd.read_csv(IN_DIR / "M08C_OBSERVED_POINT_ESTIMATES.csv").set_index("endpoint_id")
    b1_raw = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B1_COMPLETE_RAW_METRICS.csv").set_index("pipeline_id")
    b1_zw = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B1_ZERO_POSITIVE_WIDTH_METRICS.csv")
    b1_zw_corr = b1_zw[(b1_zw["condition_id"] != "CLEAN") & (b1_zw["prediction_policy"] == "RAW")].groupby("pipeline_id")["zw_mae_um"].mean()
    b2_raw = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B2_OBSERVATION_POOLED_RAW_METRICS.csv").set_index("pipeline_id")
    b2_sb = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B2_SERIES_BALANCED_RAW_METRICS.csv").set_index("pipeline_id")
    b2_ser = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B2_SERIES_LEVEL_METRICS.csv")

    # 3F vs 5F for available complete pairs (C3, C4, C5)
    f5_rows = [
        {"endpoint_id": "C1a", "three_fold_delta_um": float(obs_pts.loc["C1a", "obs_pooled_delta_um"]), "five_fold_delta_um": np.nan, "status": "HY03_5FOLD_UNAVAILABLE"},
        {"endpoint_id": "C1b", "three_fold_delta_um": float(obs_pts.loc["C1b", "obs_pooled_delta_um"]), "five_fold_delta_um": np.nan, "status": "HY03_5FOLD_UNAVAILABLE"},
        {"endpoint_id": "C2", "three_fold_delta_um": float(obs_pts.loc["C2", "obs_pooled_delta_um"]), "five_fold_delta_um": np.nan, "status": "HY03_5FOLD_UNAVAILABLE"},
        {"endpoint_id": "C3", "three_fold_delta_um": float(obs_pts.loc["C3", "obs_pooled_delta_um"]), "five_fold_delta_um": float(b1_raw.loc["ML01__RP05__AU02", "raw_mean_corrupted_mae_um"] - b1_raw.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]), "status": "COMPLETE_19098"},
        {"endpoint_id": "C4", "three_fold_delta_um": float(obs_pts.loc["C4", "obs_pooled_delta_um"]), "five_fold_delta_um": float(b1_raw.loc["ML01__RP02__AU04", "raw_worst_condition_mae_um"] - b1_raw.loc["ML01__RP05__AU04", "raw_worst_condition_mae_um"]), "status": "COMPLETE_19098"},
        {"endpoint_id": "C5", "three_fold_delta_um": float(obs_pts.loc["C5", "obs_pooled_delta_um"]), "five_fold_delta_um": float(b1_zw_corr.loc["DL03__RP05__AU03"] - b1_zw_corr.loc["ML01__RP00__AU00"]), "status": "COMPLETE_4900_ZW"},
        {"endpoint_id": "C6", "three_fold_delta_um": float(obs_pts.loc["C6", "obs_pooled_delta_um"]), "five_fold_delta_um": np.nan, "status": "PARTIAL_FM03_SEE_COMMON_SUPPORT_TABLE"},
    ]
    pd.DataFrame(f5_rows).to_csv(SENS_DIR / "M08C_THREE_FOLD_FIVE_FOLD_MATCHED_EFFECTS.csv", index=False)

    # 5F FM03 common support (15,264 rows)
    f5_cs = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08RB_20261204_110854_DESKTOP-CQB09OU" / "corrected_matched_analysis" / "M08RB_CORRECTED_FIVE_FOLD_FM03_COMMON_SUPPORT.csv")
    f5_cs.to_csv(SENS_DIR / "M08C_FIVE_FOLD_PARTIAL_COMMON_SUPPORT.csv", index=False)

    # Primary vs LOSO (all 7 endpoints available in M08B2 except C5 zero-width checked from condition metrics or series)
    # Compute C5 on LOSO from M08B2_ZERO_POSITIVE_WIDTH_METRICS.csv
    b2_zp = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "scientific_analysis" / "M08B2_ZERO_POSITIVE_WIDTH_METRICS.csv")
    b2_zw_corr = b2_zp[(b2_zp["condition_id"] != "CLEAN") & (b2_zp["prediction_policy"] == "RAW")].groupby("pipeline_id")["zw_mae_um"].mean()
    e09_zw = float(b2_zw_corr.loc["DL03__RP05__AU03"])
    e01_zw = float(b2_zw_corr.loc["ML01__RP00__AU00"])

    loso_rows = [
        {"endpoint_id": "C1a", "three_fold_obs": float(obs_pts.loc["C1a", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_clean_mae_um"] - b2_raw.loc["ML01__RP00__AU00", "raw_clean_mae_um"]), "loso_sb": float(b2_sb.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_clean_mae_um"] - b2_sb.loc["ML01__RP00__AU00", "raw_clean_mae_um"])},
        {"endpoint_id": "C1b", "three_fold_obs": float(obs_pts.loc["C1b", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - b2_raw.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]), "loso_sb": float(b2_sb.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - b2_sb.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"])},
        {"endpoint_id": "C2", "three_fold_obs": float(obs_pts.loc["C2", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - b2_raw.loc["ML01__RP05__AU04", "raw_mean_corrupted_mae_um"]), "loso_sb": float(b2_sb.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - b2_sb.loc["ML01__RP05__AU04", "raw_mean_corrupted_mae_um"])},
        {"endpoint_id": "C3", "three_fold_obs": float(obs_pts.loc["C3", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["ML01__RP05__AU02", "raw_mean_corrupted_mae_um"] - b2_raw.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]), "loso_sb": float(b2_sb.loc["ML01__RP05__AU02", "raw_mean_corrupted_mae_um"] - b2_sb.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"])},
        {"endpoint_id": "C4", "three_fold_obs": float(obs_pts.loc["C4", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["ML01__RP02__AU04", "raw_worst_condition_mae_um"] - b2_raw.loc["ML01__RP05__AU04", "raw_worst_condition_mae_um"]), "loso_sb": float(b2_sb.loc["ML01__RP02__AU04", "sb_worst_condition_mae_um"] - b2_sb.loc["ML01__RP05__AU04", "sb_worst_condition_mae_um"])},
        {"endpoint_id": "C5", "three_fold_obs": float(obs_pts.loc["C5", "obs_pooled_delta_um"]), "loso_obs": e09_zw - e01_zw, "loso_sb": np.nan},
        {"endpoint_id": "C6", "three_fold_obs": float(obs_pts.loc["C6", "obs_pooled_delta_um"]), "loso_obs": float(b2_raw.loc["FM03__RP00__AU00", "raw_clean_mae_um"] - b2_raw.loc["ML01__RP00__AU00", "raw_clean_mae_um"]), "loso_sb": float(b2_sb.loc["FM03__RP00__AU00", "raw_clean_mae_um"] - b2_sb.loc["ML01__RP00__AU00", "raw_clean_mae_um"])},
    ]
    pd.DataFrame(loso_rows).to_csv(SENS_DIR / "M08C_PRIMARY_LOSO_MATCHED_EFFECTS.csv", index=False)

    # LOSO per-Series descriptive effects
    b2_piv_c = b2_ser.pivot(index="heldout_series", columns="pipeline_id", values="clean_mae_um")
    b2_piv_m = b2_ser.pivot(index="heldout_series", columns="pipeline_id", values="mean_corrupted_mae_um")
    lser_rows = []
    for ser in b2_piv_c.index:
        lser_rows.append({
            "heldout_series": ser,
            "C1a": float(b2_piv_c.loc[ser, "HY03_SINGLE_RAW__RP00__AU04_UM01"] - b2_piv_c.loc[ser, "ML01__RP00__AU00"]),
            "C1b": float(b2_piv_m.loc[ser, "HY03_SINGLE_RAW__RP00__AU04_UM01"] - b2_piv_m.loc[ser, "ML01__RP00__AU00"]),
            "C2": float(b2_piv_m.loc[ser, "HY03_SINGLE_RAW__RP00__AU04_UM01"] - b2_piv_m.loc[ser, "ML01__RP05__AU04"]),
            "C3": float(b2_piv_m.loc[ser, "ML01__RP05__AU02"] - b2_piv_m.loc[ser, "ML01__RP00__AU00"]),
            "C6": float(b2_piv_c.loc[ser, "FM03__RP00__AU00"] - b2_piv_c.loc[ser, "ML01__RP00__AU00"]),
        })
    pd.DataFrame(lser_rows).to_csv(SENS_DIR / "M08C_LOSO_PER_SERIES_DESCRIPTIVE_EFFECTS.csv", index=False)

    pd.DataFrame([
        {"protocol": "Protocol_B_3Fold", "endpoints_available": "7/7", "note": "Primary statistical population"},
        {"protocol": "Protocol_B5_5Fold", "endpoints_available": "3/7 complete (C3,C4,C5) + C6 partial", "note": "HY03 unavailable; FM03 4/5"},
        {"protocol": "Protocol_C_LOSO", "endpoints_available": "7/7 obs-pooled; 6/7 SB", "note": "4 held-out Series"},
    ]).to_csv(SENS_DIR / "M08C_CROSS_PROTOCOL_AVAILABILITY_REGISTER.csv", index=False)

    pd.DataFrame([
        {"reference_id": "RF03_STORED_AEDWIDTH", "clean_mae_um": 34.053778, "provenance": "HISTORICAL_STORED_REFERENCE_ONLY"},
        {"reference_id": "RF04_STORED_DLMWIDTH", "clean_mae_um": 13.855390, "provenance": "HISTORICAL_STORED_REFERENCE_OVERLAP_UNRESOLVED"},
    ]).to_csv(SENS_DIR / "M08C_HISTORICAL_REFERENCE_CONTEXT.csv", index=False)


def run_stage_l_and_m09_plans() -> None:
    (INTERP_DIR / "M08C_STATISTICAL_SCIENTIFIC_REPORT.md").write_text(
        "# M08C Statistical Scientific Report\n\n"
        "- **Primary Resampling:** Series-stratified paired `Series+Image` cluster bootstrap (`10,000` draws, `seed=42`, `PCG64`, `0` invalid replicates).\n"
        "- **Key Findings (Observation-Pooled):**\n"
        "  - `C1a (E06-E01 CLEAN)`: `+4.1414 µm` (Marg 95% `[3.0787, 5.2714]`, Bonf `[2.7167, 5.6726]`, `ENTIRELY_ABOVE_ZERO`).\n"
        "  - `C1b (E06-E01 Mean Corr)`: `-14.5949 µm` (Marg 95% `[-18.5755, -10.6339]`, Bonf `[-20.4747, -9.2579]`, `ENTIRELY_BELOW_ZERO`).\n"
        "  - `C2 (E06-E07 Mean Corr)`: `+0.2946 µm` (Marg 95% `[-0.4347, 0.9418]`, Bonf `[-0.7401, 1.1292]`, `INCLUDES_ZERO`).\n"
        "  - `C3 (E05-E01 Mean Corr)`: `-14.9623 µm` (Marg 95% `[-18.8227, -11.1195]`, Bonf `[-20.5678, -9.7718]`, `ENTIRELY_BELOW_ZERO`).\n"
        "  - `C4 (E10-E07 Worst Cond)`: `-1.0027 µm` (Marg 95% `[-2.2957, 0.8071]`, Bonf `[-2.8837, 1.3153]`, `INCLUDES_ZERO`).\n"
        "  - `C5 (E09-E01 Mean Corr ZW)`: `-2.9109 µm` (Marg 95% `[-3.9695, -1.9753]`, Bonf `[-4.4126, -1.7628]`, `ENTIRELY_BELOW_ZERO`).\n"
        "  - `C6 (B09-E01 CLEAN)`: `+0.1596 µm` (Marg 95% `[-0.2452, 0.5541]`, Bonf `[-0.3960, 0.7098]`, `INCLUDES_ZERO`).\n"
        "- **Limitations:** Conditional on fixed OOF predictions, frozen 16 corruptions, 4 Series, 36 image clusters, and post-selection endpoint specification. Zero formal p-values or hypothesis tests executed.\n",
        encoding="utf-8",
    )

    # M09 planning-only docs (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    (M09_DIR / "M08C_PROPOSED_M09_CONSOLIDATED_PLAN.md").write_text(
        "# Proposed M09 Consolidated Manuscript & Reproducibility Plan\n\n**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\nConsolidate M00–M08C into Notebook 21 and bilingual IMRaD manuscript.\n",
        encoding="utf-8",
    )
    (M09_DIR / "M08C_PROPOSED_NOTEBOOK21_SPECIFICATION.md").write_text(
        "# Proposed Notebook 21 Specification (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nRead accepted predictions and saved M08C draws; replay tables/figures with zero model training/inference or new RNG draws.\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"section": "Materials & Methods", "milestone": "M00-M05C, M08C", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"section": "Results - Benchmark", "milestone": "M08AFR, M08B1, M08B2", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"section": "Results - Reference Track", "milestone": "M08R-A, M08R-B", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
        {"section": "Results - Statistical Uncertainty", "milestone": "M08C", "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"},
    ]).to_csv(M09_DIR / "M08C_MANUSCRIPT_EVIDENCE_MAPPING.csv", index=False)
    pd.DataFrame([{"table": f"T{i}", "topic": t, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"} for i, t in enumerate(["Dataset", "Registry", "Primary Metrics", "Enhancements", "Sensitivity", "Historical Ref", "M08C 7 Endpoints"], 1)]).to_csv(
        M09_DIR / "M08C_PROPOSED_MAIN_PAPER_TABLE_REGISTER.csv", index=False
    )
    pd.DataFrame([{"figure": f"F{i}", "topic": t, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"} for i, t in enumerate(["Profiles", "Grouped Splits", "Corruptions", "Benchmark", "Pareto", "Rep/Aug", "HY03", "LOSO", "Forest Plot"], 1)]).to_csv(
        M09_DIR / "M08C_PROPOSED_MAIN_PAPER_FIGURE_REGISTER.csv", index=False
    )
    pd.DataFrame([{"id": "LIM1", "limitation": "4 Series, 36 image clusters, post-selection endpoints, RF03/RF04/RF05 reference gaps."}]).to_csv(M09_DIR / "M08C_FINAL_LIMITATIONS_REGISTER.csv", index=False)
    pd.DataFrame([{"claim": "C1b/C3/C5 intervals entirely below zero", "support": "M08C conditional bootstrap", "caveat": "Not independent confirmatory p-values"}]).to_csv(M09_DIR / "M08C_FINAL_CLAIM_SUPPORT_REGISTER.csv", index=False)
    (M09_DIR / "M08C_PROPOSED_BILINGUAL_MANUSCRIPT_OUTLINE.md").write_text(
        "# Proposed Bilingual IMRaD Manuscript Outline (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nTitle -> Abstract -> Introduction -> Related Work -> Materials & Methods -> Results -> Discussion -> Limitations -> Conclusion -> Availability -> References.\n",
        encoding="utf-8",
    )
    (M09_DIR / "M08C_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Next Researcher Authorization Required\n\nAuthorize **M09** (`notebooks/21_M09_consolidated_reproducibility_and_scientific_results.ipynb` + bilingual manuscript finalization).\n",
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
    prim = pd.read_csv(RUN_DIR / "uncertainty_intervals" / "M08C_PRIMARY_OBSERVATION_POOLED_INTERVALS.csv")
    unstr = pd.read_csv(RUN_DIR / "uncertainty_intervals" / "M08C_UNSTRATIFIED_SENSITIVITY_INTERVALS.csv")
    sb_iv = pd.read_csv(RUN_DIR / "uncertainty_intervals" / "M08C_SERIES_BALANCED_SENSITIVITY_INTERVALS.csv")
    per_ser = pd.read_csv(SENS_DIR / "M08C_PER_SERIES_DESCRIPTIVE_EFFECTS.csv")
    per_img = pd.read_csv(SENS_DIR / "M08C_PER_IMAGE_DESCRIPTIVE_EFFECTS.csv")
    loso = pd.read_csv(SENS_DIR / "M08C_PRIMARY_LOSO_MATCHED_EFFECTS.csv")
    clusters = pd.read_csv(RUN_DIR / "evidence_identity" / "M08C_CLUSTER_REGISTER.csv")
    c4_rep = pd.read_csv(RUN_DIR / "bootstrap_results" / "M08C_WORST_CONDITION_REPLICATE_REGISTER.csv.gz")

    # 1. Primary 7-endpoint forest plot (Marginal + Bonferroni)
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    y = np.arange(len(prim))
    ax.axvline(0.0, color="black", linestyle="--", linewidth=0.9)
    ax.hlines(y, prim["bonf_lo"], prim["bonf_hi"], color="#94a3b8", linewidth=3, label="Bonferroni 99.29% (0.05/7)")
    ax.hlines(y, prim["marg_lo"], prim["marg_hi"], color="#2563eb", linewidth=6, label="Marginal 95%")
    ax.scatter(prim["observed_delta_um"], y, color="#dc2626", zorder=5, s=45, label="Observed Point Estimate")
    ax.set_yticks(y)
    ax.set_yticklabels(prim["endpoint_id"])
    ax.set_xlabel("Signed Effect Delta = A - B (µm)")
    ax.set_title("M08C Primary Series-Stratified Cluster Bootstrap Forest Plot (N=10,000)")
    ax.invert_yaxis()
    ax.legend(fontsize=8)
    ax.grid(True, axis="x", alpha=0.3)
    save_fig(fig, "fig01_primary_forest_plot", prim)

    # 2. Marginal vs Bonferroni interval widths
    fig, ax = plt.subplots(figsize=(8, 4.5))
    x = np.arange(len(prim))
    ax.bar(x - 0.18, prim["marg_hi"] - prim["marg_lo"], width=0.36, label="Marginal 95% Width")
    ax.bar(x + 0.18, prim["bonf_hi"] - prim["bonf_lo"], width=0.36, label="Bonferroni 99.29% Width")
    ax.set_xticks(x)
    ax.set_xticklabels(prim["endpoint_id"])
    ax.set_ylabel("Interval Width (µm)")
    ax.set_title("Marginal vs Bonferroni-Adjusted Interval Widths")
    ax.legend()
    save_fig(fig, "fig02_marginal_vs_bonferroni_width", prim[["endpoint_id", "marg_lo", "marg_hi", "bonf_lo", "bonf_hi"]])

    # 3. Primary Stratified vs Unstratified sensitivity
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.axvline(0.0, color="black", linestyle="--", linewidth=0.9)
    ax.hlines(y - 0.15, prim["marg_lo"], prim["marg_hi"], color="#2563eb", linewidth=4, label="Stratified Obs-Pooled")
    ax.hlines(y + 0.15, unstr["marg_lo"], unstr["marg_hi"], color="#f59e0b", linewidth=4, label="Unstratified Obs-Pooled")
    ax.set_yticks(y)
    ax.set_yticklabels(prim["endpoint_id"])
    ax.set_xlabel("Signed Effect Delta (µm)")
    ax.set_title("Stratified vs Unstratified Marginal 95% Intervals")
    ax.invert_yaxis()
    ax.legend()
    save_fig(fig, "fig03_stratified_vs_unstratified", unstr)

    # 4. Observation-Pooled vs Series-Balanced (Stratified)
    sb_str = sb_iv[sb_iv["scheme"] == "STRATIFIED_SERIES_IMAGE_CLUSTER"].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.axvline(0.0, color="black", linestyle="--", linewidth=0.9)
    ax.hlines(y - 0.15, prim["marg_lo"], prim["marg_hi"], color="#2563eb", linewidth=4, label="Observation-Pooled")
    ax.hlines(y + 0.15, sb_str["marg_lo"], sb_str["marg_hi"], color="#0d9488", linewidth=4, label="Series-Balanced")
    ax.set_yticks(y)
    ax.set_yticklabels(prim["endpoint_id"])
    ax.set_xlabel("Signed Effect Delta (µm)")
    ax.set_title("Observation-Pooled vs Series-Balanced Marginal 95% Intervals")
    ax.invert_yaxis()
    ax.legend()
    save_fig(fig, "fig04_obs_pooled_vs_series_balanced", sb_str)

    # 5. Bootstrap distributions (7 subplots)
    rep_df = pd.read_csv(RUN_DIR / "bootstrap_results" / "M08C_BOOTSTRAP_REPLICATE_EFFECTS.csv.gz")
    rep_prim = rep_df[(rep_df["scheme"] == "STRATIFIED_SERIES_IMAGE_CLUSTER") & (rep_df["estimand"] == "OBSERVATION_POOLED")]
    fig, axes = plt.subplots(2, 4, figsize=(13, 6))
    for i, eid in enumerate(ENDPOINT_IDS):
        ax_i = axes.flat[i]
        vals = rep_prim.loc[rep_prim["endpoint_id"] == eid, "delta_um"]
        ax_i.hist(vals, bins=35, color="#3b82f6", alpha=0.75)
        ax_i.axvline(0.0, color="black", linestyle="--", linewidth=0.8)
        ax_i.set_title(eid)
    axes.flat[7].axis("off")
    fig.suptitle("Primary Stratified Bootstrap Distributions (10,000 Draws)")
    fig.tight_layout()
    save_fig(fig, "fig05_bootstrap_distributions")

    # 6. Per-Series descriptive effect heatmap
    piv_s = per_ser.pivot(index="endpoint_id", columns="Series", values="delta_um").loc[list(ENDPOINT_IDS)]
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    im = ax.imshow(piv_s.values, cmap="RdBu_r", aspect="auto", vmin=-25, vmax=25)
    ax.set_xticks(range(len(piv_s.columns)))
    ax.set_xticklabels(piv_s.columns, rotation=20, ha="right")
    ax.set_yticks(range(len(piv_s.index)))
    ax.set_yticklabels(piv_s.index)
    for r_i in range(piv_s.shape[0]):
        for c_i in range(piv_s.shape[1]):
            ax.text(c_i, r_i, f"{piv_s.values[r_i, c_i]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax, label="Delta (µm)")
    ax.set_title("Per-Series Descriptive Effects (Delta = A - B µm)")
    save_fig(fig, "fig06_per_series_heatmap", per_ser)

    # 7. Per-image descriptive effect boxplot
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    data_i = [per_img.loc[(per_img["endpoint_id"] == e) & (per_img["valid"]), "delta_um"].to_numpy() for e in ENDPOINT_IDS]
    ax.boxplot(data_i, tick_labels=list(ENDPOINT_IDS))
    ax.axhline(0.0, color="black", linestyle="--", linewidth=0.8)
    ax.set_ylabel("Image-Level Delta (µm)")
    ax.set_title("Distribution of Within-Image Descriptive Effects (36 Clusters)")
    save_fig(fig, "fig07_per_image_effects", per_img)

    # 8. C4 worst condition identity distribution across primary replicates
    c4_p = c4_rep[(c4_rep["scheme"] == "STRATIFIED_SERIES_IMAGE_CLUSTER") & (c4_rep["estimand"] == "OBSERVATION_POOLED")]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    c4_p["e10_worst_cond"].value_counts().plot(kind="bar", ax=axes[0], title="C4 Model A (E10) Worst Condition")
    c4_p["e07_worst_cond"].value_counts().plot(kind="bar", ax=axes[1], title="C4 Model B (E07) Worst Condition")
    fig.tight_layout()
    save_fig(fig, "fig08_c4_worst_cond_freq")

    # 9. C5 zero-width cluster support
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(clusters["cluster_index"], clusters["n_zero_width"], color="#0d9488")
    ax.set_xlabel("Canonical Cluster Index (0–35)")
    ax.set_ylabel("Zero-Width Observations")
    ax.set_title("Zero-Width Support Across 36 Series+Image Clusters (Total=4,900)")
    save_fig(fig, "fig09_c5_zero_width_clusters", clusters[["cluster_index", "Series", "Image", "n_obs", "n_zero_width"]])

    # 10. Cluster size & Series composition
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(clusters["cluster_index"], clusters["n_obs"], color="#6366f1")
    ax.set_xlabel("Canonical Cluster Index (0–35)")
    ax.set_ylabel("Observations")
    ax.set_title("Observation Count Across 36 Series+Image Clusters (Total=19,098)")
    save_fig(fig, "fig10_cluster_sizes")

    # 11. 3F vs 5F matched sensitivity (C3, C4, C5)
    f5_df = pd.read_csv(SENS_DIR / "M08C_THREE_FOLD_FIVE_FOLD_MATCHED_EFFECTS.csv").dropna(subset=["five_fold_delta_um"])
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    x5 = np.arange(len(f5_df))
    ax.bar(x5 - 0.18, f5_df["three_fold_delta_um"], width=0.36, label="3-Fold Protocol B")
    ax.bar(x5 + 0.18, f5_df["five_fold_delta_um"], width=0.36, label="5-Fold Sensitivity")
    ax.set_xticks(x5)
    ax.set_xticklabels(f5_df["endpoint_id"])
    ax.axhline(0.0, color="black", linewidth=0.8)
    ax.set_ylabel("Delta (µm)")
    ax.set_title("3-Fold vs 5-Fold Descriptive Effects (Complete Pairs: C3, C4, C5)")
    ax.legend()
    save_fig(fig, "fig11_3f_vs_5f_effects", f5_df)

    # 12. Primary vs LOSO descriptive sensitivity
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    xl = np.arange(len(loso))
    ax.bar(xl - 0.18, loso["three_fold_obs"], width=0.36, label="3-Fold Protocol B")
    ax.bar(xl + 0.18, loso["loso_obs"], width=0.36, label="LOSO Protocol C")
    ax.set_xticks(xl)
    ax.set_xticklabels(loso["endpoint_id"])
    ax.axhline(0.0, color="black", linewidth=0.8)
    ax.set_ylabel("Delta (µm)")
    ax.set_title("Primary 3-Fold vs LOSO Observation-Pooled Effects")
    ax.legend()
    save_fig(fig, "fig12_3f_vs_loso_effects", loso)

    # 13. Clean accuracy vs robustness Pareto context (Protocol B)
    pb = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M08AFR_20261202_150110_DESKTOP-CQB09OU" / "analysis" / "M08AFR_INTEGRATED_TRACK_II_LEADERBOARD.csv")
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.scatter(pb["raw_clean_mae_um"], pb["raw_mean_corrupted_mae_um"], s=80, color="#2563eb")
    for _, r in pb.iterrows():
        ax.annotate(r["approved_role"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=8)
    ax.set_xlabel("Clean MAE (µm)")
    ax.set_ylabel("Mean Corrupted MAE (µm)")
    ax.set_title("Protocol B Track II Clean vs Corrupted Trade-off Context")
    ax.grid(True, alpha=0.3)
    save_fig(fig, "fig13_pareto_context")

    # 14. Final evidence coverage overview
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ev = pd.read_csv(RUN_DIR / "historical_closure" / "M08C_FINAL_ACCEPTED_OUTER_EVIDENCE_REGISTER.csv").iloc[:3]
    ax.bar(ev["protocol"], ev["accepted_rows"] / 1e6, color=["#2563eb", "#0d9488", "#4f46e5"])
    ax.set_ylabel("Accepted Prediction Rows (Millions)")
    ax.set_title("Final Accepted Outer AI Evidence (Total = 13.25M Rows)")
    ax.tick_params(axis="x", rotation=10)
    save_fig(fig, "fig14_evidence_coverage", ev)

    # 15. Final research roadmap
    fig, ax = plt.subplots(figsize=(9, 3.2))
    ax.axis("off")
    ax.text(0.05, 0.5, "M00-M08B2 AI Benchmark (CLOSED, 13.25M preds)\n-> M08R-A/B Reference Track (CLOSED, stored AED/DLM + AED V2 diagnostic)\n-> M08C Cluster-Aware Bootstrap (COMPLETE, 20,000 draws, 7 endpoints)\n-> M09 Consolidated Reproducibility & Manuscript (PROPOSED_NOT_AUTHORIZED)", bbox=dict(boxstyle="round,pad=0.6", facecolor="#f8fafc", edgecolor="#334155"), fontsize=9.5)
    ax.set_title("krkCMd Research Roadmap & Final M08C Closure")
    save_fig(fig, "fig15_final_roadmap")
    return 15


def create_and_execute_notebook20() -> dict[str, Any]:
    nb = new_notebook()
    cells = [
        new_markdown_cell("# Notebook 20 — M08C Cluster-Aware Statistical Analysis & Conditional Uncertainty\n\n"
                          "**Authorization:** `D-031A–D-031L` (`ANALYSIS_ONLY`, replay of saved PCG64 cluster bootstrap draws)."),
        new_code_cell(f"import json, sys\nfrom pathlib import Path\nimport numpy as np\nimport pandas as pd\nfrom IPython.display import display, Image\n\n"
                      f"REPO_ROOT = Path(r'{REPO_ROOT}')\nsys.path.insert(0, str(REPO_ROOT))\n"
                      f"RUN_DIR = Path(r'{RUN_DIR}')\n"
                      "from src.evaluation.m08c_cluster_statistics import ENDPOINT_IDS, evaluate_endpoints_from_multiplicity\n"
                      "from src.evaluation.m08c_intervals import compute_intervals\n"
                      "print('Run Dir:', RUN_DIR)"),
        new_markdown_cell("## 1. Replay Sufficient Statistics & Observed Point Estimates"),
        new_code_cell("clusters = pd.read_csv(RUN_DIR / 'evidence_identity' / 'M08C_CLUSTER_REGISTER.csv').sort_values('cluster_index')\n"
                      "ss = np.load(RUN_DIR / 'statistical_inputs' / 'M08C_CLUSTER_SUFFICIENT_STATISTICS.npz')\n"
                      "zw = np.load(RUN_DIR / 'statistical_inputs' / 'M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz')\n"
                      "S, N, S_zero, N_zero = ss['S'], ss['N'], zw['S_zero'], zw['N_zero']\n"
                      "obs_replayed = evaluate_endpoints_from_multiplicity(np.ones((1, 36)), S, N, S_zero, N_zero)\n"
                      "for eid in ENDPOINT_IDS:\n"
                      "    print(eid, f\"{float(obs_replayed['effects'][eid][0][0]):.6f} um\")"),
        new_markdown_cell("## 2. Replay Saved Stratified & Unstratified Bootstrap Draws (No New RNG Calls)"),
        new_code_cell("mult_npz = np.load(RUN_DIR / 'resampling_draws' / 'M08C_CLUSTER_MULTIPLICITY_MATRICES.npz')\n"
                      "s_mult, u_mult = mult_npz['stratified_mult'], mult_npz['unstratified_mult']\n"
                      "res_p = evaluate_endpoints_from_multiplicity(s_mult, S, N, S_zero, N_zero)\n"
                      "rows = []\n"
                      "for eid in ENDPOINT_IDS:\n"
                      "    iv = compute_intervals(res_p['effects'][eid][0], res_p['valid'][eid], include_bonferroni=True)\n"
                      "    rows.append({'endpoint_id': eid, 'obs_um': float(obs_replayed['effects'][eid][0][0]), **iv})\n"
                      "display(pd.DataFrame(rows))"),
        new_markdown_cell("## 3. Sensitivity, Verification & Visualizations"),
        new_code_cell("display(pd.read_csv(RUN_DIR / 'descriptive_sensitivity' / 'M08C_PER_SERIES_DESCRIPTIVE_EFFECTS.csv').pivot(index='endpoint_id', columns='Series', values='delta_um'))\n"
                      "display(pd.read_csv(RUN_DIR / 'descriptive_sensitivity' / 'M08C_PRIMARY_LOSO_MATCHED_EFFECTS.csv'))\n"
                      "print((RUN_DIR / 'independent_verification' / 'M08C_INDEPENDENT_STATISTICAL_VERIFICATION.json').read_text())\n"
                      "for fn in ['fig01_primary_forest_plot.png', 'fig03_stratified_vs_unstratified.png', 'fig05_bootstrap_distributions.png', 'fig06_per_series_heatmap.png']:\n"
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
    before = json.loads((RUN_DIR / "historical_closure" / "M08C_ENVIRONMENT_VERIFICATION.json").read_text(encoding="utf-8"))
    after_envs, unchanged = [], 0
    for env in before["environments"]:
        snap = capture_env_snapshot(env["venv"])
        matched = (snap["pip_freeze_sha256"] == env["pip_freeze_sha256"]) and (snap["pyvenv_cfg_sha256"] == env["pyvenv_cfg_sha256"])
        if matched:
            unchanged += 1
        snap["matched_before"] = matched
        after_envs.append(snap)
    after_obj = {"run_id": RUN_DIR.name, "phase": "after", "total_envs": len(after_envs), "unchanged_count": unchanged, "all_unchanged": unchanged == len(after_envs), "environments": after_envs}
    (RUN_DIR / "historical_closure" / "M08C_ENVIRONMENT_VERIFICATION_AFTER.json").write_text(json.dumps(after_obj, indent=2), encoding="utf-8")

    prot_df = pd.read_csv(RUN_DIR / "historical_closure" / "M08C_PROTECTED_FILE_REGISTER.csv")
    prot_rows = []
    for _, r in prot_df.iterrows():
        p = Path(r["path"])
        cur_sha = sha256_file(p) if p.exists() else None
        prot_rows.append({"path": r["path"], "exists": p.exists(), "expected_sha256": r["sha256"], "actual_sha256": cur_sha, "matched": cur_sha == r["sha256"]})
    prot_obj = {"total": len(prot_rows), "matched": sum(1 for x in prot_rows if x["matched"]), "all_matched": all(x["matched"] for x in prot_rows)}
    (RUN_DIR / "historical_closure" / "M08C_PROTECTED_FILE_VERIFICATION.json").write_text(json.dumps(prot_obj, indent=2), encoding="utf-8")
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
    rev_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["governance", "historical_closure", "historical_provenance", "statistical_contract", "uncertainty_intervals", "scientific_interpretation", "independent_verification", "figures", "m09_planning"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    rev_files += [(NB_PATH, "repo/notebooks/20_M08C_cluster_aware_statistical_analysis.ipynb"), (NB_HTML, "repo/notebooks/20_M08C_cluster_aware_statistical_analysis.html"), (REPO_ROOT / "docs" / "DECISIONS.md", "repo/docs/DECISIONS.md")]
    zips.append(make_verified_zip(FOR_REVIEW / "M08C_review_package.zip", rev_files))

    in_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["evidence_identity", "statistical_inputs", "historical_provenance"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    zips.append(make_verified_zip(FOR_REVIEW / "M08C_statistical_input_evidence.zip", in_files))

    boot_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["resampling_draws", "bootstrap_results", "uncertainty_intervals", "independent_verification"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    zips.append(make_verified_zip(FOR_REVIEW / "M08C_bootstrap_evidence.zip", boot_files))

    exec_files = [(p, str(p.relative_to(RUN_DIR))) for sub in ["persistent_ledger", "tests", "preflight", "source_snapshots"] for p in sorted((RUN_DIR / sub).rglob("*")) if p.is_file()]
    for py_p in list((REPO_ROOT / "src" / "evaluation").glob("m08c*.py")) + list((REPO_ROOT / "scripts").glob("*m08c*.py")) + [REPO_ROOT / "tests" / "test_m08c_statistical_analysis.py"]:
        exec_files.append((py_p, f"code/{py_p.relative_to(REPO_ROOT)}"))
    zips.append(make_verified_zip(FOR_REVIEW / "M08C_execution_source_evidence.zip", exec_files))

    sens_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted(SENS_DIR.rglob("*")) if p.is_file()]
    sens_files += [(p, str(p.relative_to(RUN_DIR))) for p in sorted(FIG_DIR.glob("*_data.csv"))]
    zips.append(make_verified_zip(FOR_REVIEW / "M08C_descriptive_sensitivity_evidence.zip", sens_files))

    integ = {"run_id": RUN_DIR.name, "all_ok": all(z["ok"] for z in zips), "archives": zips}
    (FOR_REVIEW / "M08C_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(integ, indent=2), encoding="utf-8")
    lines = [f"{z['sha256']}  {z['zip']}" for z in zips] + [f"{sha256_file(FOR_REVIEW / 'M08C_ARCHIVE_INTEGRITY_VERIFICATION.json')}  M08C_ARCHIVE_INTEGRITY_VERIFICATION.json"]
    (FOR_REVIEW / "M08C_SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return integ


def main() -> None:
    run_stage_k_descriptive_sensitivity()
    run_stage_l_and_m09_plans()
    n_figs = generate_figures()
    nb_info = create_and_execute_notebook20()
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
