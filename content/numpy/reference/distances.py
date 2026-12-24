"""Reference solution: pairwise distances."""

import numpy as np


def pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """X: (N, D), Y: (M, D) -> (N, M)"""
    x2 = (X ** 2).sum(axis=1)[:, None]            # (N, 1)
    y2 = (Y ** 2).sum(axis=1)[None, :]            # (1, M)
    d = x2 + y2 - 2.0 * X @ Y.T                   # (N, M)
    return np.maximum(d, 0.0)                     # round-off can give tiny negatives


def batched_pairwise_sq_dists(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """X: (B, N, D), Y: (B, M, D) -> (B, N, M)"""
    x2 = (X ** 2).sum(-1)[:, :, None]             # (B, N, 1)
    y2 = (Y ** 2).sum(-1)[:, None, :]             # (B, 1, M)
    xy = np.einsum("bnd,bmd->bnm", X, Y)          # same as X @ Y.swapaxes(1, 2)
    return np.maximum(x2 + y2 - 2.0 * xy, 0.0)


def _self_test() -> None:
    X = np.array([[0.0, 0.0], [1.0, 1.0]])
    Y = np.array([[1.0, 0.0], [2.0, 2.0]])
    assert np.allclose(pairwise_sq_dists(X, Y), [[1.0, 8.0], [1.0, 2.0]])
    rng = np.random.default_rng(0)
    A, B = rng.normal(size=(5, 3)), rng.normal(size=(4, 3))
    ref = ((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)
    assert np.allclose(pairwise_sq_dists(A, B), ref)
    d = pairwise_sq_dists(A, A)
    assert np.allclose(np.diag(d), 0.0) and (d >= 0).all()
    Xb, Yb = rng.normal(size=(2, 5, 3)), rng.normal(size=(2, 4, 3))
    out = batched_pairwise_sq_dists(Xb, Yb)
    assert out.shape == (2, 5, 4)
    assert all(np.allclose(out[b], pairwise_sq_dists(Xb[b], Yb[b])) for b in range(2))


if __name__ == "__main__":
    _self_test()
    print("ok")
