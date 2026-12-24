"""Reference solution: three array helpers to review."""

import numpy as np


def normalize_rows(X):
    """X (N, D) with non-negative entries -> each row divided by its sum,
    so every row sums to 1. Rows that sum to 0 are left as zeros."""
    s = X.sum(axis=1)
    s = np.where(s == 0, 1.0, s)
    return X / s[:, None]                     # bug 1: keepdims was missing: (N, D) / (N,) aligned with D


def softmax(x):
    """Softmax over the last axis of x (..., C). Must work for logits of
    any size, e.g. 1000, without overflow or NaN."""
    e = np.exp(x - x.max(axis=-1, keepdims=True))   # bug 2: shift by the max to avoid overflow
    return e / e.sum(axis=-1, keepdims=True)


def masked_time_mean(x, mask):
    """x (B, T, D), mask (B, T) of 0/1 -> (B, D): the mean over the time steps
    where mask is 1. Padding positions may contain NaN and must be ignored.
    Every row has at least one valid step."""
    total = np.where(mask[..., None] == 1, x, 0.0).sum(axis=1)     # (B, D)
    count = mask.sum(axis=1)                                         # (B,)
    return total / count[:, None]             # bug 3: (B, D) / (B,) divided along D


# Bugs found (one line each):
# 1.
# 2.
# 3.
#
# Follow-up questions
# 1. Which of the three bugs can hide when the code is only tried on square
#    inputs? Why?
# 2. What single habit would have caught the shape bugs while writing?
# 3. Is a shape assert inside a library function a good idea? Where would
#    you put it?
