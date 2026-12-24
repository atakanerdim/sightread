"""k-means, PCA and k-NN."""

import numpy as np


def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, n_iter: int = 100) -> tuple[np.ndarray, np.ndarray]:
    """Lloyd's algorithm. Returns (centers (k, D), labels (N,)).

    - Init: k DISTINCT data points chosen with rng.choice(N, size=k, replace=False).
    - Repeat up to n_iter times: assign each point to its nearest center
      (squared Euclidean; ties -> the lower center index, which argmin gives),
      then move each center to the mean of its points. A center with no
      points keeps its previous position. Stop early when no label changes.
    """
    raise NotImplementedError("Write your code here")


def inertia(X: np.ndarray, centers: np.ndarray, labels: np.ndarray) -> float:
    """Sum of squared distances from each point to its assigned center."""
    raise NotImplementedError("Write your code here")


class PCA:
    """PCA via SVD of the centered data.

    PCA(n_components).fit(X) sets:
      mean_ (D,), components_ (n_components, D) - orthonormal rows, sorted by
      explained variance (largest first), explained_variance_ (n_components,)
      = S**2 / (N - 1) for the kept singular values S.
    transform(X) -> (N, n_components);  inverse_transform(Z) -> (N, D).
    n_components must be between 1 and min(N, D), else ValueError (in fit).
    """

    def __init__(self, n_components: int):
        raise NotImplementedError("Write your code here")


def knn_predict(X_train: np.ndarray, y_train: np.ndarray, X_query: np.ndarray, k: int) -> np.ndarray:
    """Majority vote of the k nearest training points (squared Euclidean) for
    every query -> (Q,) labels. y_train holds ints 0..C-1. Ties between labels
    -> the smallest label (np.bincount(...).argmax() does that)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. k-means depends on the initialization. What does k-means++ change, and
#    why run several restarts?
# 2. Why are the signs of PCA components arbitrary, and how did the tests
#    deal with that?
# 3. kNN has no training step. What is its prediction cost for Q queries and
#    N training points, and how do real systems make it faster?
