"""Reference solution: numerical stability."""

import numpy as np


def logsumexp(x: np.ndarray, axis: int = -1) -> np.ndarray:
    m = x.max(axis=axis, keepdims=True)
    return (m + np.log(np.exp(x - m).sum(axis=axis, keepdims=True))).squeeze(axis)


def sigmoid(z: np.ndarray) -> np.ndarray:
    e = np.exp(-np.abs(z))                              # never overflows: exponent <= 0
    return np.where(z >= 0, 1.0 / (1.0 + e), e / (1.0 + e))


def softplus(z: np.ndarray) -> np.ndarray:
    return np.maximum(z, 0) + np.log1p(np.exp(-np.abs(z)))


def bce_with_logits(z: np.ndarray, y: np.ndarray) -> float:
    # -[y * (-softplus(-z)) + (1 - y) * (-softplus(z))]
    return float(np.mean(y * softplus(-z) + (1 - y) * softplus(z)))


def running_total(x: np.ndarray) -> np.ndarray:
    return np.cumsum(x, dtype=np.float64)
