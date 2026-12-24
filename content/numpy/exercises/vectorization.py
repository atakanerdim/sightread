"""Vectorization."""

import numpy as np


def batched_matvec(A: np.ndarray, x: np.ndarray) -> np.ndarray:
    """A (B, N, D), x (B, D) -> (B, N).
    Loop version: out[b] = A[b] @ x[b] for every b."""
    raise NotImplementedError("Write your code here")


def bilinear_scores(Q: np.ndarray, W: np.ndarray, K: np.ndarray) -> np.ndarray:
    """Q (B, T, D), W (D, E), K (B, S, E) -> (B, T, S).
    Loop version: out[b, t, s] = Q[b, t] @ W @ K[b, s].
    (Attention scores with a learned matrix look exactly like this.)"""
    raise NotImplementedError("Write your code here")


def pairwise_l1(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """X (N, D), Y (M, D) -> (N, M) with out[i, j] = sum(|X[i] - Y[j]|).
    (No expansion trick exists for L1: use broadcasting.)"""
    raise NotImplementedError("Write your code here")


def window_means(x: np.ndarray, w: int) -> np.ndarray:
    """x (n,), w >= 1 -> (n - w + 1,) means of every window of w consecutive
    values. Loop version: [x[i:i + w].mean() for i in range(n - w + 1)].
    Hint: one np.cumsum (with a 0 in front) gives every window sum at once."""
    raise NotImplementedError("Write your code here")


def trace_of_product(A: np.ndarray, B: np.ndarray) -> float:
    """trace(A @ B) for A (N, M), B (M, N) WITHOUT forming A @ B
    (that would cost O(N^2 M)). Use einsum or an element-wise product: O(NM)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. pairwise_l1 builds an (N, M, D) array. For N = M = 10**4 and D = 128 in
#    float32, how much memory is that? How would you process it in chunks?
# 2. In window_means, why is the cumsum trick O(n) while the loop is O(n * w)?
#    Which numerical problem can cumsum have on a long float32 series?
# 3. Write the einsum string you used in bilinear_scores and read it aloud.
