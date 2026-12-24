"""Reference solution: k nearest neighbours."""

import numpy as np


def pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    x2 = (X ** 2).sum(axis=1)[:, None]
    y2 = (Y ** 2).sum(axis=1)[None, :]
    return np.maximum(x2 + y2 - 2.0 * X @ Y.T, 0.0)


def knn_indices(X_query: np.ndarray, X_ref: np.ndarray, k: int) -> np.ndarray:
    """(Q, D), (R, D) -> (Q, k) indices of nearest refs, sorted by distance."""
    if not 1 <= k <= len(X_ref):
        raise ValueError(f"need 1 <= k <= {len(X_ref)}")
    d = pairwise_sq_dists(X_query, X_ref)                   # (Q, R)
    part = np.argpartition(d, kth=k - 1, axis=1)[:, :k]     # unordered top-k, O(R)
    part_d = np.take_along_axis(d, part, axis=1)            # (Q, k)
    order = np.argsort(part_d, axis=1)
    return np.take_along_axis(part, order, axis=1)


def _self_test() -> None:
    ref = np.array([[0.0], [10.0], [3.0], [7.0]])
    q = np.array([[2.0], [9.0]])
    assert knn_indices(q, ref, 2).tolist() == [[2, 0], [1, 3]]          # by hand, nearest first
    assert knn_indices(q, ref, 1).tolist() == [[2], [1]]
    rng = np.random.default_rng(0)
    A, B = rng.normal(size=(6, 3)), rng.normal(size=(20, 3))
    full = np.argsort(((A[:, None] - B[None]) ** 2).sum(-1), axis=1)[:, :5]
    assert np.array_equal(knn_indices(A, B, 5), full)
    try:
        knn_indices(q, ref, 5)
        assert False, "expected ValueError"
    except ValueError:
        pass


if __name__ == "__main__":
    _self_test()
    print("ok")
