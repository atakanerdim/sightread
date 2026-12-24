"""Reference solution: broadcasting."""

import numpy as np


def standardize_columns(X: np.ndarray, eps: float = 1e-8) -> np.ndarray:
    return (X - X.mean(axis=0)) / (X.std(axis=0) + eps)            # (N, D) - (D,)


def normalize_rows(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    norms = np.linalg.norm(X, axis=1, keepdims=True)                 # (N, 1)
    return X / np.maximum(norms, eps)                                # (N, D) / (N, 1)


def subtract_channel_mean(images: np.ndarray, mean: np.ndarray) -> np.ndarray:
    return images - mean[:, None, None]                              # (B, C, H, W) - (C, 1, 1)


def outer_difference(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return a[:, None] - b[None, :]                                   # (N, 1) - (1, M)


def value_loss(values: np.ndarray, returns: np.ndarray) -> float:
    v = values.reshape(-1)                                           # (B, 1) -> (B,)
    if v.shape != returns.shape:
        raise ValueError(f"values {values.shape} and returns {returns.shape} do not match")
    return float(((v - returns) ** 2).mean())
