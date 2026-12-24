"""Reference solution: vectorization."""

import numpy as np


def batched_matvec(A: np.ndarray, x: np.ndarray) -> np.ndarray:
    return np.einsum("bnd,bd->bn", A, x)                    # or (A @ x[..., None])[..., 0]


def bilinear_scores(Q: np.ndarray, W: np.ndarray, K: np.ndarray) -> np.ndarray:
    return np.einsum("btd,de,bse->bts", Q, W, K)


def pairwise_l1(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    return np.abs(X[:, None, :] - Y[None, :, :]).sum(axis=-1)   # (N, M, D) -> (N, M)


def window_means(x: np.ndarray, w: int) -> np.ndarray:
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])   # (n + 1,)
    return (c[w:] - c[:-w]) / w                                  # (n - w + 1,)


def trace_of_product(A: np.ndarray, B: np.ndarray) -> float:
    return float(np.einsum("ij,ji->", A, B))                     # sum_ij A[i,j] * B[j,i]
