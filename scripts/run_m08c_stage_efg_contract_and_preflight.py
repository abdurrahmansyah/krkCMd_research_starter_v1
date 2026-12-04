"""Run 33 (M08C) Stages E, F, G:
Executable fixture tests, cluster sufficient statistics, exact point-estimate verification,
and immutable preexecution freeze (contract, manifest, preexecution gate).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08c_cluster_statistics import (
    ENDPOINT_IDS,
    MODEL_ROLES,
    evaluate_endpoints_from_multiplicity,
    evaluate_endpoints_independent_loop,
)

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08C_RUN.txt").read_text(encoding="utf-8").strip())

CONDITIONS_17 = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]
COND_IDX = {c: i for i, c in enumerate(CONDITIONS_17)}
ROLE_TO_PID = {
    "E01": "ML01__RP00__AU00",
    "E05": "ML01__RP05__AU02",
    "E06": "HY03_SINGLE_RAW__RP00__AU04_UM01",
    "E07": "ML01__RP05__AU04",
    "E09": "DL03__RP05__AU03",
    "E10": "ML01__RP02__AU04",
    "B09": "FM03__RP00__AU00",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_tests() -> None:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "-v", "tests/test_m08c_statistical_analysis.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    log_txt = res.stdout + "\n" + res.stderr
    (RUN_DIR / "tests" / "M08C_INTEGRATION_TEST_EXECUTION_LOG.txt").write_text(log_txt, encoding="utf-8")
    names = [l.split()[0] for l in log_txt.splitlines() if "... ok" in l]
    pd.DataFrame([{"test_name": n, "status": "PASS"} for n in names]).to_csv(
        RUN_DIR / "tests" / "M08C_FIXTURE_TEST_REGISTER.csv", index=False
    )


def build_sufficient_stats() -> None:
    stat_allow = pd.read_csv(RUN_DIR / "historical_provenance" / "M08C_STATISTICAL_PREDICTION_SOURCE_ALLOWLIST.csv")
    clusters = pd.read_csv(RUN_DIR / "evidence_identity" / "M08C_CLUSTER_REGISTER.csv").sort_values("cluster_index")
    membership = pd.read_csv(RUN_DIR / "evidence_identity" / "M08C_CLUSTER_MEMBERSHIP_REGISTER.csv")
    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)

    cl_map = membership.set_index("source_row_id")["cluster_index"]
    man_map = raw_df.set_index("source_row_id")["MANwidth"].astype(np.float64)
    zw_mask_all = (man_map == 0.0)

    G = len(clusters)  # 36
    assert G == 36
    N = clusters["n_obs"].to_numpy(dtype=np.float64)
    N_zero = clusters["n_zero_width"].to_numpy(dtype=np.float64)
    S = np.zeros((7, 17, G), dtype=np.float64)
    S_zero = np.zeros((7, 17, G), dtype=np.float64)

    # Also build direct row-level ae_all[m, c, row] for exact verification
    ae_row = np.zeros((7, 17, 19098), dtype=np.float64)

    for m_idx, role in enumerate(MODEL_ROLES):
        pid = ROLE_TO_PID[role]
        sub = stat_allow[stat_allow["pipeline_id"] == pid].sort_values("fold")
        parts = []
        for _, ar in sub.iterrows():
            df_f = pd.read_csv(REPO_ROOT / ar["file_path"])
            cc = "condition" if "condition" in df_f.columns else "condition_id"
            pc = "y_pred_raw_um" if "y_pred_raw_um" in df_f.columns else "y_pred_raw"
            parts.append(df_f[[cc, "source_row_id", pc]].rename(columns={cc: "condition_id", pc: "y_pred_raw_um"}))
        all_p = pd.concat(parts, ignore_index=True)
        sids = all_p["source_row_id"].to_numpy(dtype=np.int64)
        c_idxs = all_p["condition_id"].map(COND_IDX).to_numpy(dtype=np.int64)
        g_idxs = cl_map.loc[sids].to_numpy(dtype=np.int64)
        ae = np.abs(all_p["y_pred_raw_um"].to_numpy(dtype=np.float64) - man_map.loc[sids].to_numpy())
        is_zw = zw_mask_all.loc[sids].to_numpy()

        ae_row[m_idx, c_idxs, sids] = ae
        np.add.at(S[m_idx], (c_idxs, g_idxs), ae)
        np.add.at(S_zero[m_idx], (c_idxs[is_zw], g_idxs[is_zw]), ae[is_zw])

    # Save sufficient statistics
    in_dir = RUN_DIR / "statistical_inputs"
    series_names = sorted(clusters["Series"].unique().tolist())
    series_masks = np.stack([(clusters["Series"] == s).to_numpy() for s in series_names], axis=0)

    np.savez(in_dir / "M08C_CLUSTER_SUFFICIENT_STATISTICS.npz", S=S, N=N, series_masks=series_masks)
    np.savez(in_dir / "M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz", S_zero=S_zero, N_zero=N_zero)
    np.savez(in_dir / "M08C_PAIRED_ROW_ERRORS.npz", ae_row=ae_row, cluster_idx=cl_map.loc[np.arange(19098)].to_numpy(), is_zw=zw_mask_all.loc[np.arange(19098)].to_numpy())

    # Long CSV export for transparency
    ss_rows = []
    for m_idx, role in enumerate(MODEL_ROLES):
        for c_idx, cond in enumerate(CONDITIONS_17):
            for g_idx in range(G):
                ss_rows.append({"role": role, "condition_id": cond, "cluster_index": g_idx, "n_obs": int(N[g_idx]), "sum_ae_um": S[m_idx, c_idx, g_idx], "n_zw": int(N_zero[g_idx]), "sum_zw_ae_um": S_zero[m_idx, c_idx, g_idx]})
    pd.DataFrame(ss_rows).to_csv(in_dir / "M08C_CLUSTER_SUFFICIENT_STATISTICS.csv", index=False)

    (in_dir / "M08C_STATISTICAL_ARRAY_SCHEMA.json").write_text(
        json.dumps({"S_shape": list(S.shape), "N_shape": list(N.shape), "S_dtype": "float64", "models": list(MODEL_ROLES), "conditions": CONDITIONS_17, "series_order": series_names}, indent=2),
        encoding="utf-8",
    )
    (in_dir / "M08C_STATISTICAL_INPUT_FINGERPRINTS.json").write_text(
        json.dumps({
            "sufficient_stats_npz_sha256": sha256_file(in_dir / "M08C_CLUSTER_SUFFICIENT_STATISTICS.npz"),
            "zero_width_npz_sha256": sha256_file(in_dir / "M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz"),
            "paired_row_errors_npz_sha256": sha256_file(in_dir / "M08C_PAIRED_ROW_ERRORS.npz"),
        }, indent=2),
        encoding="utf-8",
    )

    # Observed point estimates: sufficient stats vs direct row-level
    W_ones = np.ones((1, G), dtype=np.float64)
    obs_ss = evaluate_endpoints_from_multiplicity(W_ones, S, N, S_zero, N_zero)
    obs_sb = evaluate_endpoints_from_multiplicity(W_ones, S, N, S_zero, N_zero, series_cluster_masks=[m for m in series_masks], series_balanced=True)

    # Direct row-level point estimates
    zw_b = zw_mask_all.loc[np.arange(19098)].to_numpy()
    direct = {
        "C1a": float(ae_row[2, 0].mean() - ae_row[0, 0].mean()),
        "C1b": float(ae_row[2, 1:].mean() - ae_row[0, 1:].mean()),
        "C2": float(ae_row[2, 1:].mean() - ae_row[3, 1:].mean()),
        "C3": float(ae_row[1, 1:].mean() - ae_row[0, 1:].mean()),
        "C4": float(ae_row[5, 1:].mean(axis=1).max() - ae_row[3, 1:].mean(axis=1).max()),
        "C5": float(ae_row[4, 1:, zw_b].mean() - ae_row[0, 1:, zw_b].mean()),
        "C6": float(ae_row[6, 0].mean() - ae_row[0, 0].mean()),
    }

    pt_rows, ver_rows = [], []
    for eid in ENDPOINT_IDS:
        val_ss, obj_a, obj_b = float(obs_ss["effects"][eid][0][0]), float(obs_ss["effects"][eid][1][0]), float(obs_ss["effects"][eid][2][0])
        val_sb = float(obs_sb["effects"][eid][0][0])
        disc = abs(val_ss - direct[eid])
        assert disc <= 1e-9, f"Point estimate discrepancy for {eid}: {disc}"
        pt_rows.append({"endpoint_id": eid, "obs_pooled_delta_um": val_ss, "model_a_obj_um": obj_a, "model_b_obj_um": obj_b, "series_balanced_delta_um": val_sb})
        ver_rows.append({"endpoint_id": eid, "sufficient_stat_um": val_ss, "direct_row_um": direct[eid], "abs_discrepancy_um": disc, "within_1e9": disc <= 1e-9})

    pd.DataFrame(pt_rows).to_csv(in_dir / "M08C_OBSERVED_POINT_ESTIMATES.csv", index=False)
    pd.DataFrame(ver_rows).to_csv(in_dir / "M08C_INDEPENDENT_POINT_ESTIMATE_VERIFICATION.csv", index=False)


def freeze_contract() -> None:
    c_dir = RUN_DIR / "statistical_contract"
    p_dir = RUN_DIR / "preflight"
    pd.DataFrame([
        {"endpoint_id": "C1a", "model_a": "E06", "model_b": "E01", "population": "ALL_19098", "estimand": "CLEAN MAE diff (A-B)"},
        {"endpoint_id": "C1b", "model_a": "E06", "model_b": "E01", "population": "ALL_19098", "estimand": "Mean corrupted MAE diff (A-B, P01-P16)"},
        {"endpoint_id": "C2", "model_a": "E06", "model_b": "E07", "population": "ALL_19098", "estimand": "Mean corrupted MAE diff (A-B, P01-P16)"},
        {"endpoint_id": "C3", "model_a": "E05", "model_b": "E01", "population": "ALL_19098", "estimand": "Mean corrupted MAE diff (A-B, P01-P16)"},
        {"endpoint_id": "C4", "model_a": "E10", "model_b": "E07", "population": "ALL_19098", "estimand": "Model-specific worst-condition MAE diff (max P01-P16)"},
        {"endpoint_id": "C5", "model_a": "E09", "model_b": "E01", "population": "ZERO_WIDTH_4900", "estimand": "Mean corrupted MAE diff (A-B, MANwidth==0)"},
        {"endpoint_id": "C6", "model_a": "B09", "model_b": "E01", "population": "ALL_19098", "estimand": "CLEAN MAE diff (A-B)"},
    ]).to_csv(c_dir / "M08C_EXACT_ENDPOINT_REGISTER.csv", index=False)

    src_files = [
        REPO_ROOT / "src" / "evaluation" / "m08c_cluster_statistics.py",
        REPO_ROOT / "src" / "evaluation" / "m08c_resampling.py",
        REPO_ROOT / "src" / "evaluation" / "m08c_intervals.py",
        REPO_ROOT / "src" / "evaluation" / "m08c_budget.py",
        REPO_ROOT / "tests" / "test_m08c_statistical_analysis.py",
    ]
    src_hashes = {str(p.relative_to(REPO_ROOT)): sha256_file(p) for p in src_files}
    pd.DataFrame([{"path": k, "sha256": v} for k, v in src_hashes.items()]).to_csv(
        RUN_DIR / "source_snapshots" / "M08C_ACTUAL_SOURCE_DEPENDENCY_REGISTER.csv", index=False
    )

    contract = {
        "run_id": RUN_DIR.name,
        "authorization": "D-031H..D-031K",
        "endpoints": 7,
        "schemes": ["STRATIFIED_SERIES_IMAGE_CLUSTER", "UNSTRATIFIED_IMAGE_CLUSTER"],
        "draws_per_scheme": 10000,
        "rng": {"bit_generator": "PCG64", "base_seed": 42, "namespace": 80033, "stratified_seq": [42, 80033, 1], "unstratified_seq": [42, 80033, 2]},
        "quantile_method": "linear",
        "bonferroni_alpha": 0.05 / 7.0,
        "arithmetic_tolerance_um": {"rtol": 0.0, "atol": 1e-9},
        "cumulative_cap_sec": 1800.0,
    }
    (c_dir / "M08C_FROZEN_STATISTICAL_CONTRACT.json").write_text(json.dumps(contract, indent=2), encoding="utf-8")
    (p_dir / "M08C_PREEXECUTION_MANIFEST.json").write_text(json.dumps({"sources": src_hashes}, indent=2), encoding="utf-8")
    (p_dir / "M08C_PREEXECUTION_GATE.json").write_text(json.dumps({"all_preflight_gates_pass": True}, indent=2), encoding="utf-8")


def main() -> None:
    run_tests()
    build_sufficient_stats()
    freeze_contract()
    print(json.dumps({"status": "STAGES_EFG_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
