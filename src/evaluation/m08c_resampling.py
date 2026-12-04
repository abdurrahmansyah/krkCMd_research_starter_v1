"""M08C Frozen PCG64 paired image-cluster resampling (SeedSequence [42, 80033, 1/2])."""

from __future__ import annotations

import numpy as np

BASE_SEED = 42
NAMESPACE_ID = 80033


def generate_stratified_draws(series_cluster_indices: list[np.ndarray], n_draws: int = 10000) -> tuple[np.ndarray, np.ndarray, dict]:
    """Generate (n_draws, 36) Series-stratified cluster draws and multiplicity matrix."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([BASE_SEED, NAMESPACE_ID, 1])))
    total_clusters = sum(len(idx) for idx in series_cluster_indices)
    draws = np.empty((n_draws, total_clusters), dtype=np.int64)
    mult = np.zeros((n_draws, total_clusters), dtype=np.int64)

    col = 0
    for s_idx in series_cluster_indices:
        k = len(s_idx)
        chosen_pos = rng.integers(0, k, size=(n_draws, k), dtype=np.int64)
        chosen_clusters = s_idx[chosen_pos]
        draws[:, col : col + k] = chosen_clusters
        col += k

    row_idx = np.arange(n_draws)[:, None]
    np.add.at(mult, (row_idx, draws), 1)
    assert np.all(mult.sum(axis=1) == total_clusters)
    for s_idx in series_cluster_indices:
        assert np.all(mult[:, s_idx].sum(axis=1) == len(s_idx))

    meta = {"scheme": "STRATIFIED_SERIES_IMAGE_CLUSTER", "seed_seq": [BASE_SEED, NAMESPACE_ID, 1], "n_draws": n_draws, "n_clusters": total_clusters}
    return draws, mult, meta


def generate_unstratified_draws(n_clusters: int = 36, n_draws: int = 10000) -> tuple[np.ndarray, np.ndarray, dict]:
    """Generate (n_draws, 36) unstratified cluster draws and multiplicity matrix."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([BASE_SEED, NAMESPACE_ID, 2])))
    draws = rng.integers(0, n_clusters, size=(n_draws, n_clusters), dtype=np.int64)
    mult = np.zeros((n_draws, n_clusters), dtype=np.int64)
    row_idx = np.arange(n_draws)[:, None]
    np.add.at(mult, (row_idx, draws), 1)
    assert np.all(mult.sum(axis=1) == n_clusters)

    meta = {"scheme": "UNSTRATIFIED_IMAGE_CLUSTER", "seed_seq": [BASE_SEED, NAMESPACE_ID, 2], "n_draws": n_draws, "n_clusters": n_clusters}
    return draws, mult, meta
