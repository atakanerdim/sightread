"""k nearest neighbours."""

import numpy as np


def pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """Squared Euclidean distances: X (N, D), Y (M, D) -> (N, M)."""
    raise NotImplementedError("Write your code here")


def knn_indices(X_query: np.ndarray, X_ref: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k nearest reference points for every query, nearest first.

    X_query (Q, D), X_ref (R, D) -> (Q, k) ints. 1 <= k <= R, else ValueError.
    Do not sort all R distances per query: find the k smallest with
    np.argpartition, then sort only those k. No Python loops.
    """
    raise NotImplementedError("Write your code here")
