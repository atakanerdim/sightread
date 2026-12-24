"""Pairwise distances."""

import numpy as np


def pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """Squared Euclidean distances: X (N, D), Y (M, D) -> (N, M).

    Use ||x - y||^2 = ||x||^2 + ||y||^2 - 2 x.y, so memory stays O(N * M).
    Distances are never negative, even after round-off. No Python loops.
    """
    raise NotImplementedError("Write your code here")


def batched_pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """The same for batches: X (B, N, D), Y (B, M, D) -> (B, N, M).
    Each batch is compared only with its own batch."""
    raise NotImplementedError("Write your code here")
