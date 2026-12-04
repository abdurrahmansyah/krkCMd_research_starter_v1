"""M08C Cluster-level sufficient statistics and exact 7-endpoint evaluation (ANALYSIS_ONLY)."""

from __future__ import annotations

from typing import Any
import numpy as np

ENDPOINT_IDS = ("C1a", "C1b", "C2", "C3", "C4", "C5", "C6")

# Model index mapping in sufficient-stat tensor S[m, c, g]
MODEL_ROLES = ("E01", "E05", "E06", "E07", "E09", "E10", "B09")
MODEL_IDX = {r: i for i, r in enumerate(MODEL_ROLES)}


def evaluate_endpoints_from_multiplicity(
    W: np.ndarray,
    S: np.ndarray,
    N: np.ndarray,
    S_zero: np.ndarray,
    N_zero: np.ndarray,
    series_cluster_masks: list[np.ndarray] | None = None,
    series_balanced: bool = False,
) -> dict[str, Any]:
    """Vectorized evaluation of all 7 approved endpoints over multiplicity matrix W (B, G).

    S: (M, 17, G) float64 — condition 0 is CLEAN, conditions 1..16 are P01..P16.
    N: (G,) float64
    S_zero: (M, 17, G) float64
    N_zero: (G,) float64
    """
    W_f = np.asarray(W, dtype=np.float64)
    if W_f.ndim == 1:
        W_f = W_f[None, :]
    B, G = W_f.shape
    assert S.shape[2] == G and N.shape == (G,) and N_zero.shape == (G,)

    if not series_balanced:
        den_all = W_f @ N  # (B,)
        den_zw = W_f @ N_zero  # (B,)
        # Weighted sums: (M, 17, G) x (G, B) -> (M, 17, B) -> (B, M, 17)
        num_all = np.einsum("mcg,bg->bmc", S, W_f)
        num_zw = np.einsum("mcg,bg->bmc", S_zero, W_f)

        with np.errstate(divide="ignore", invalid="ignore"):
            mae_all = num_all / den_all[:, None, None]  # (B, M, 17)
            mae_zw = num_zw / den_zw[:, None, None]    # (B, M, 17)
    else:
        assert series_cluster_masks is not None and len(series_cluster_masks) == 4
        mae_s_all = []
        mae_s_zw = []
        valid_sb_all = np.ones(B, dtype=bool)
        valid_sb_zw = np.ones(B, dtype=bool)
        for mask in series_cluster_masks:
            Wm = W_f[:, mask]
            d_all = Wm @ N[mask]
            d_zw = Wm @ N_zero[mask]
            valid_sb_all &= (d_all > 0)
            valid_sb_zw &= (d_zw > 0)
            with np.errstate(divide="ignore", invalid="ignore"):
                mae_s_all.append(np.einsum("mcg,bg->bmc", S[:, :, mask], Wm) / d_all[:, None, None])
                mae_s_zw.append(np.einsum("mcg,bg->bmc", S_zero[:, :, mask], Wm) / d_zw[:, None, None])
        mae_all = np.mean(np.stack(mae_s_all, axis=0), axis=0)
        mae_zw = np.mean(np.stack(mae_s_zw, axis=0), axis=0)

    e01, e05, e06, e07, e09, e10, b09 = (MODEL_IDX[k] for k in MODEL_ROLES)
    corr_mean = np.mean(mae_all[:, :, 1:], axis=2)  # (B, M) over P01..P16 ONLY
    corr_zw_mean = np.mean(mae_zw[:, :, 1:], axis=2)

    # C4: model-specific max over P01..P16
    e10_worst_idx = np.argmax(mae_all[:, e10, 1:], axis=1) + 1
    e07_worst_idx = np.argmax(mae_all[:, e07, 1:], axis=1) + 1
    e10_worst_val = np.max(mae_all[:, e10, 1:], axis=1)
    e07_worst_val = np.max(mae_all[:, e07, 1:], axis=1)

    effects = {
        "C1a": (mae_all[:, e06, 0] - mae_all[:, e01, 0], mae_all[:, e06, 0], mae_all[:, e01, 0]),
        "C1b": (corr_mean[:, e06] - corr_mean[:, e01], corr_mean[:, e06], corr_mean[:, e01]),
        "C2": (corr_mean[:, e06] - corr_mean[:, e07], corr_mean[:, e06], corr_mean[:, e07]),
        "C3": (corr_mean[:, e05] - corr_mean[:, e01], corr_mean[:, e05], corr_mean[:, e01]),
        "C4": (e10_worst_val - e07_worst_val, e10_worst_val, e07_worst_val),
        "C5": (corr_zw_mean[:, e09] - corr_zw_mean[:, e01], corr_zw_mean[:, e09], corr_zw_mean[:, e01]),
        "C6": (mae_all[:, b09, 0] - mae_all[:, e01, 0], mae_all[:, b09, 0], mae_all[:, e01, 0]),
    }

    if not series_balanced:
        valid_all = (W_f @ N) > 0
        valid_zw = (W_f @ N_zero) > 0
    else:
        valid_all = valid_sb_all
        valid_zw = valid_sb_zw

    valid_map = {eid: (valid_zw.copy() if eid == "C5" else valid_all.copy()) for eid in ENDPOINT_IDS}
    return {
        "effects": effects,
        "valid": valid_map,
        "c4_e10_worst_cond_idx": e10_worst_idx,
        "c4_e07_worst_cond_idx": e07_worst_idx,
    }


def evaluate_endpoints_independent_loop(
    W: np.ndarray,
    S: np.ndarray,
    N: np.ndarray,
    S_zero: np.ndarray,
    N_zero: np.ndarray,
    series_cluster_masks: list[np.ndarray] | None = None,
    series_balanced: bool = False,
) -> dict[str, np.ndarray]:
    """Independent non-einsum per-replicate reduction for verification."""
    W_f = np.asarray(W, dtype=np.float64)
    B = W_f.shape[0]
    out = {eid: np.full(B, np.nan, dtype=np.float64) for eid in ENDPOINT_IDS}
    e01, e05, e06, e07, e09, e10, b09 = (MODEL_IDX[k] for k in MODEL_ROLES)

    for b in range(B):
        wb = W_f[b]
        if not series_balanced:
            da = float(np.sum(wb * N))
            dz = float(np.sum(wb * N_zero))
            ma = np.tensordot(S, wb, axes=([2], [0])) / da if da > 0 else np.full((7, 17), np.nan)
            mz = np.tensordot(S_zero, wb, axes=([2], [0])) / dz if dz > 0 else np.full((7, 17), np.nan)
        else:
            ma_list, mz_list = [], []
            ok_a, ok_z = True, True
            for mask in series_cluster_masks:
                wbm = wb[mask]
                da = float(np.sum(wbm * N[mask]))
                dz = float(np.sum(wbm * N_zero[mask]))
                if da <= 0:
                    ok_a = False
                else:
                    ma_list.append(np.tensordot(S[:, :, mask], wbm, axes=([2], [0])) / da)
                if dz <= 0:
                    ok_z = False
                else:
                    mz_list.append(np.tensordot(S_zero[:, :, mask], wbm, axes=([2], [0])) / dz)
            ma = np.mean(ma_list, axis=0) if ok_a else np.full((7, 17), np.nan)
            mz = np.mean(mz_list, axis=0) if ok_z else np.full((7, 17), np.nan)

        out["C1a"][b] = ma[e06, 0] - ma[e01, 0]
        out["C1b"][b] = float(np.mean(ma[e06, 1:]) - np.mean(ma[e01, 1:]))
        out["C2"][b] = float(np.mean(ma[e06, 1:]) - np.mean(ma[e07, 1:]))
        out["C3"][b] = float(np.mean(ma[e05, 1:]) - np.mean(ma[e01, 1:]))
        out["C4"][b] = float(np.max(ma[e10, 1:]) - np.max(ma[e07, 1:]))
        out["C5"][b] = float(np.mean(mz[e09, 1:]) - np.mean(mz[e01, 1:]))
        out["C6"][b] = ma[b09, 0] - ma[e01, 0]
    return out
