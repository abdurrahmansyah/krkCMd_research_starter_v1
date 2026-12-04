"""Run 33 (M08C) Stages H, I, J:
One bounded paired cluster-bootstrap cycle (20,000 draws), independent saved-draw verification
(full 10k loop + direct row-level replay), and marginal/Bonferroni interval reporting.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08c_budget import init_stat_ledger, record_scheme
from src.evaluation.m08c_cluster_statistics import (
    ENDPOINT_IDS,
    MODEL_IDX,
    evaluate_endpoints_from_multiplicity,
    evaluate_endpoints_independent_loop,
)
from src.evaluation.m08c_intervals import QUANTILE_METHOD, compute_intervals
from src.evaluation.m08c_resampling import generate_stratified_draws, generate_unstratified_draws
from src.evaluation.m08rb_gates import get_process_peak_rss_mb

RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08C_RUN.txt").read_text(encoding="utf-8").strip())
IN_DIR = RUN_DIR / "statistical_inputs"
DRAW_DIR = RUN_DIR / "resampling_draws"
BOOT_DIR = RUN_DIR / "bootstrap_results"
IV_DIR = RUN_DIR / "uncertainty_intervals"
VER_DIR = RUN_DIR / "independent_verification"
LEDGER_DB = RUN_DIR / "persistent_ledger" / "m08c_statistical_budget.sqlite"

CONDITIONS_17 = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    t_cycle0 = time.monotonic()

    clusters = pd.read_csv(RUN_DIR / "evidence_identity" / "M08C_CLUSTER_REGISTER.csv").sort_values("cluster_index")
    series_names = sorted(clusters["Series"].unique().tolist())
    series_cluster_indices = [clusters.loc[clusters["Series"] == s, "cluster_index"].to_numpy(dtype=np.int64) for s in series_names]
    series_masks = [(clusters["Series"] == s).to_numpy() for s in series_names]

    ss_npz = np.load(IN_DIR / "M08C_CLUSTER_SUFFICIENT_STATISTICS.npz")
    zw_npz = np.load(IN_DIR / "M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz")
    S, N = ss_npz["S"], ss_npz["N"]
    S_zero, N_zero = zw_npz["S_zero"], zw_npz["N_zero"]
    obs_pts = pd.read_csv(IN_DIR / "M08C_OBSERVED_POINT_ESTIMATES.csv").set_index("endpoint_id")

    auth_hash = sha256_file(RUN_DIR / "governance" / "M08C_RESEARCHER_AUTHORIZATION.md")
    contract_hash = sha256_file(RUN_DIR / "statistical_contract" / "M08C_FROZEN_STATISTICAL_CONTRACT.json")
    manifest_hash = sha256_file(RUN_DIR / "preflight" / "M08C_PREEXECUTION_MANIFEST.json")
    init_stat_ledger(LEDGER_DB, RUN_DIR.name, auth_hash, contract_hash, manifest_hash, max_draws=20000, max_cum_sec=1800.0)

    # 1. Generate & persist draws once
    t_s0 = time.monotonic()
    s_draws, s_mult, s_meta = generate_stratified_draws(series_cluster_indices, n_draws=10000)
    np.savez(DRAW_DIR / "M08C_STRATIFIED_CLUSTER_DRAWS.npz", draws=s_draws, multiplicity=s_mult)
    el_s_draw = time.monotonic() - t_s0
    s_sha = sha256_file(DRAW_DIR / "M08C_STRATIFIED_CLUSTER_DRAWS.npz")
    record_scheme(LEDGER_DB, RUN_DIR.name, "STRATIFIED_SERIES_IMAGE_CLUSTER", "FINALIZED", 10000, el_s_draw, s_sha)

    t_u0 = time.monotonic()
    u_draws, u_mult, u_meta = generate_unstratified_draws(n_clusters=36, n_draws=10000)
    np.savez(DRAW_DIR / "M08C_UNSTRATIFIED_CLUSTER_DRAWS.npz", draws=u_draws, multiplicity=u_mult)
    el_u_draw = time.monotonic() - t_u0
    u_sha = sha256_file(DRAW_DIR / "M08C_UNSTRATIFIED_CLUSTER_DRAWS.npz")
    record_scheme(LEDGER_DB, RUN_DIR.name, "UNSTRATIFIED_IMAGE_CLUSTER", "FINALIZED", 10000, el_u_draw, u_sha)

    np.savez(DRAW_DIR / "M08C_CLUSTER_MULTIPLICITY_MATRICES.npz", stratified_mult=s_mult, unstratified_mult=u_mult)
    (DRAW_DIR / "M08C_RNG_CONTRACT.json").write_text(
        json.dumps({"numpy_version": np.__version__, "stratified": s_meta, "unstratified": u_meta}, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([
        {"scheme": "STRATIFIED_SERIES_IMAGE_CLUSTER", "n_draws": 10000, "shape": str(s_draws.shape), "sha256": s_sha},
        {"scheme": "UNSTRATIFIED_IMAGE_CLUSTER", "n_draws": 10000, "shape": str(u_draws.shape), "sha256": u_sha},
    ]).to_csv(DRAW_DIR / "M08C_RESAMPLING_DRAW_REGISTER.csv", index=False)
    (DRAW_DIR / "M08C_RESAMPLING_DRAW_VERIFICATION.json").write_text(
        json.dumps({
            "stratified_sum_ok": bool(np.all(s_mult.sum(axis=1) == 36)),
            "stratified_within_series_ok": bool(all(np.all(s_mult[:, idx].sum(axis=1) == len(idx)) for idx in series_cluster_indices)),
            "unstratified_sum_ok": bool(np.all(u_mult.sum(axis=1) == 36)),
        }, indent=2),
        encoding="utf-8",
    )

    # 2. Evaluate all 7 endpoints across 2 schemes x 2 estimand types
    rep_rows = []
    invalid_rows = []
    c4_rows = []
    iv_all_rows = []
    disc_rows = []

    configs = [
        ("STRATIFIED_SERIES_IMAGE_CLUSTER", s_mult, "OBSERVATION_POOLED", False, True),
        ("STRATIFIED_SERIES_IMAGE_CLUSTER", s_mult, "SERIES_BALANCED", True, False),
        ("UNSTRATIFIED_IMAGE_CLUSTER", u_mult, "OBSERVATION_POOLED", False, False),
        ("UNSTRATIFIED_IMAGE_CLUSTER", u_mult, "SERIES_BALANCED", True, False),
    ]

    for scheme, W_mat, estimand, is_sb, is_primary in configs:
        res_vec = evaluate_endpoints_from_multiplicity(W_mat, S, N, S_zero, N_zero, series_cluster_masks=series_masks, series_balanced=is_sb)
        res_ind = evaluate_endpoints_independent_loop(W_mat, S, N, S_zero, N_zero, series_cluster_masks=series_masks, series_balanced=is_sb)

        # C4 worst condition replicate register
        e10_c = res_vec["c4_e10_worst_cond_idx"]
        e07_c = res_vec["c4_e07_worst_cond_idx"]
        for r_i in range(len(W_mat)):
            c4_rows.append({"scheme": scheme, "estimand": estimand, "replicate_id": r_i, "e10_worst_cond": CONDITIONS_17[int(e10_c[r_i])], "e07_worst_cond": CONDITIONS_17[int(e07_c[r_i])]})

        for eid in ENDPOINT_IDS:
            eff, obj_a, obj_b = res_vec["effects"][eid]
            v_mask = res_vec["valid"][eid]
            # Check independent loop agreement on valid replicates
            max_loop_disc = float(np.max(np.abs(eff[v_mask] - res_ind[eid][v_mask]))) if np.any(v_mask) else 0.0
            assert max_loop_disc <= 1e-9, f"Independent loop discrepancy on {scheme}/{estimand}/{eid}: {max_loop_disc}"
            disc_rows.append({"scheme": scheme, "estimand": estimand, "endpoint_id": eid, "max_abs_discrepancy_um": max_loop_disc, "within_1e9": max_loop_disc <= 1e-9})

            for r_i in range(len(W_mat)):
                is_v = bool(v_mask[r_i])
                if not is_v:
                    invalid_rows.append({"scheme": scheme, "estimand": estimand, "replicate_id": r_i, "endpoint_id": eid, "reason": "ZERO_DENOMINATOR_OR_MISSING_SERIES"})
                rep_rows.append({
                    "scheme": scheme, "replicate_id": r_i, "estimand": estimand, "endpoint_id": eid,
                    "delta_um": float(eff[r_i]) if is_v else np.nan,
                    "obj_a_um": float(obj_a[r_i]) if is_v else np.nan,
                    "obj_b_um": float(obj_b[r_i]) if is_v else np.nan,
                    "valid": is_v,
                })

            iv = compute_intervals(eff, v_mask, include_bonferroni=is_primary)
            obs_col = "obs_pooled_delta_um" if not is_sb else "series_balanced_delta_um"
            iv_all_rows.append({
                "scheme": scheme,
                "estimand": estimand,
                "is_primary": is_primary,
                "endpoint_id": eid,
                "observed_delta_um": float(obs_pts.loc[eid, obs_col]),
                **iv,
            })

    pd.DataFrame(rep_rows).to_csv(BOOT_DIR / "M08C_BOOTSTRAP_REPLICATE_EFFECTS.csv.gz", index=False, compression="gzip")
    pd.DataFrame(invalid_rows).to_csv(BOOT_DIR / "M08C_INVALID_REPLICATE_REGISTER.csv", index=False)
    pd.DataFrame(c4_rows).to_csv(BOOT_DIR / "M08C_WORST_CONDITION_REPLICATE_REGISTER.csv.gz", index=False, compression="gzip")

    iv_df = pd.DataFrame(iv_all_rows)
    iv_df.to_csv(IV_DIR / "M08C_ALL_APPROVED_ENDPOINT_RESULTS.csv", index=False)
    iv_df[iv_df["is_primary"]].to_csv(IV_DIR / "M08C_PRIMARY_OBSERVATION_POOLED_INTERVALS.csv", index=False)
    iv_df[(iv_df["scheme"] == "UNSTRATIFIED_IMAGE_CLUSTER") & (iv_df["estimand"] == "OBSERVATION_POOLED")].to_csv(IV_DIR / "M08C_UNSTRATIFIED_SENSITIVITY_INTERVALS.csv", index=False)
    iv_df[iv_df["estimand"] == "SERIES_BALANCED"].to_csv(IV_DIR / "M08C_SERIES_BALANCED_SENSITIVITY_INTERVALS.csv", index=False)

    (IV_DIR / "M08C_BONFERRONI_INTERVAL_CONTRACT.json").write_text(
        json.dumps({"family_size": 7, "family_alpha": 0.05, "per_endpoint_alpha": 0.05 / 7.0, "adjusted_level": 1.0 - 0.05 / 7.0, "q_lo": 0.05 / 14.0, "q_hi": 1.0 - 0.05 / 14.0, "quantile_method": QUANTILE_METHOD}, indent=2),
        encoding="utf-8",
    )
    prim_df = iv_df[iv_df["is_primary"]].copy()
    prim_df[["endpoint_id", "n_valid", "n_invalid", "marg_dir", "bonf_dir"]].to_csv(IV_DIR / "M08C_INTERVAL_DIRECTION_REGISTER.csv", index=False)
    prim_df[["endpoint_id", "observed_delta_um", "boot_mean", "boot_median", "boot_sd", "marg_lo", "marg_hi", "bonf_lo", "bonf_hi", "marg_dir", "bonf_dir"]].to_csv(IV_DIR / "M08C_EFFECT_SIZE_SUMMARY.csv", index=False)
    pd.DataFrame([
        {"endpoint_id": r["endpoint_id"], "n_valid": int(r["n_valid"]), "bonf_q_lo": 0.05 / 14.0, "bonf_q_hi": 1.0 - 0.05 / 14.0, "approx_tail_order_positions": int(round(r["n_valid"] * 0.05 / 14.0)), "quantile_method": QUANTILE_METHOD}
        for _, r in prim_df.iterrows()
    ]).to_csv(IV_DIR / "M08C_INTERVAL_TAIL_RESOLUTION.csv", index=False)

    # 3. Direct row-level replay verification on [0, 1, 9, 99, 999, 4999, 9999]
    row_npz = np.load(IN_DIR / "M08C_PAIRED_ROW_ERRORS.npz")
    ae_row = row_npz["ae_row"]
    cl_idx_row = row_npz["cluster_idx"]
    is_zw_row = row_npz["is_zw"]
    replay_indices = [0, 1, 9, 99, 999, 4999, 9999]
    replay_rows = []
    for scheme, W_mat in [("STRATIFIED_SERIES_IMAGE_CLUSTER", s_mult), ("UNSTRATIFIED_IMAGE_CLUSTER", u_mult)]:
        res_vec = evaluate_endpoints_from_multiplicity(W_mat, S, N, S_zero, N_zero)
        for r_idx in replay_indices:
            w_row = W_mat[r_idx][cl_idx_row].astype(np.float64)
            den = float(np.sum(w_row))
            den_zw = float(np.sum(w_row[is_zw_row]))
            dir_e = {
                "C1a": float((ae_row[2, 0] @ w_row - ae_row[0, 0] @ w_row) / den),
                "C1b": float((np.mean(ae_row[2, 1:] @ w_row) - np.mean(ae_row[0, 1:] @ w_row)) / den),
                "C2": float((np.mean(ae_row[2, 1:] @ w_row) - np.mean(ae_row[3, 1:] @ w_row)) / den),
                "C3": float((np.mean(ae_row[1, 1:] @ w_row) - np.mean(ae_row[0, 1:] @ w_row)) / den),
                "C4": float((np.max(ae_row[5, 1:] @ w_row) - np.max(ae_row[3, 1:] @ w_row)) / den),
                "C5": float((np.mean(ae_row[4, 1:][:, is_zw_row] @ w_row[is_zw_row]) - np.mean(ae_row[0, 1:][:, is_zw_row] @ w_row[is_zw_row])) / den_zw) if den_zw > 0 else float("nan"),
                "C6": float((ae_row[6, 0] @ w_row - ae_row[0, 0] @ w_row) / den),
            }
            for eid in ENDPOINT_IDS:
                ss_val = float(res_vec["effects"][eid][0][r_idx])
                disc = abs(ss_val - dir_e[eid])
                assert disc <= 1e-9, f"Row replay discrepancy on {scheme} #{r_idx} {eid}: {disc}"
                replay_rows.append({"scheme": scheme, "replicate_id": r_idx, "endpoint_id": eid, "ss_val_um": ss_val, "direct_row_val_um": dir_e[eid], "abs_discrepancy_um": disc})

    pd.DataFrame(replay_rows).to_csv(VER_DIR / "M08C_DIRECT_ROW_LEVEL_REPLAY_VERIFICATION.csv", index=False)
    pd.DataFrame(disc_rows).to_csv(VER_DIR / "M08C_NUMERICAL_DISCREPANCY_REGISTER.csv", index=False)
    prim_df[["endpoint_id", "marg_lo", "marg_hi", "bonf_lo", "bonf_hi", "marg_dir", "bonf_dir"]].to_csv(VER_DIR / "M08C_INDEPENDENT_INTERVAL_VERIFICATION.csv", index=False)

    total_el = time.monotonic() - t_cycle0
    (VER_DIR / "M08C_INDEPENDENT_STATISTICAL_VERIFICATION.json").write_text(
        json.dumps({
            "verified": True,
            "max_loop_discrepancy_um": float(pd.DataFrame(disc_rows)["max_abs_discrepancy_um"].max()),
            "max_row_replay_discrepancy_um": float(pd.DataFrame(replay_rows)["abs_discrepancy_um"].max()),
            "invalid_replicates_total": len(invalid_rows),
        }, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([{"cycle": "M08C_BOUNDED_CYCLE_1", "total_draws": 20000, "elapsed_sec": total_el, "cap_sec": 1800.0}]).to_csv(
        RUN_DIR / "persistent_ledger" / "M08C_STATISTICAL_EXECUTION_REGISTER.csv", index=False
    )
    (RUN_DIR / "persistent_ledger" / "M08C_STATISTICAL_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({"schemes_executed": 2, "stratified_draws": 10000, "unstratified_draws": 10000, "total_draws": 20000, "elapsed_sec": total_el, "cap_sec": 1800.0, "new_model_fits": 0, "formal_pvalues": 0}, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([{"phase": "bootstrap_and_verification", "elapsed_sec": total_el, "peak_rss_mb": get_process_peak_rss_mb()}]).to_csv(
        RUN_DIR / "persistent_ledger" / "M08C_RESOURCE_USAGE.csv", index=False
    )
    print(json.dumps({"elapsed_sec": total_el, "invalid_replicates": len(invalid_rows), "primary_summary": prim_df[["endpoint_id", "observed_delta_um", "marg_lo", "marg_hi", "bonf_lo", "bonf_hi", "bonf_dir"]].to_dict(orient="records")}, indent=2))


if __name__ == "__main__":
    main()
