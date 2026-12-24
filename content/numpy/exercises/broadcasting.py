"""Broadcasting."""

import numpy as np


def standardize_columns(X: np.ndarray, eps: float = 1e-8) -> np.ndarray:
    """X (N, D) -> each column with mean 0 and std 1: (X - mean) / (std + eps).
    Statistics per column, np.std with ddof=0."""
    raise NotImplementedError("Write your code here")


def normalize_rows(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    """X (N, D) -> each row divided by its L2 norm, so every row has norm 1.
    A row of zeros must stay zeros (no NaN): divide by max(norm, eps)."""
    raise NotImplementedError("Write your code here")


def subtract_channel_mean(images: np.ndarray, mean: np.ndarray) -> np.ndarray:
    """images (B, C, H, W), mean (C,) -> images - mean for each channel.
    Careful: (B, C, H, W) - (C,) aligns (C,) with W, not with C."""
    raise NotImplementedError("Write your code here")


def outer_difference(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """a (N,), b (M,) -> (N, M) with out[i, j] = a[i] - b[j]."""
    raise NotImplementedError("Write your code here")


def value_loss(values: np.ndarray, returns: np.ndarray) -> float:
    """Mean squared error between a critic's values and the returns.

    values come from a network with shape (B, 1); returns have shape (B,).
    The correct answer pairs values[i] with returns[i]. Avoid the silent
    (B, B) broadcasting bug, and raise ValueError if the batch sizes differ.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Write the shapes of every step of subtract_channel_mean.
# 2. In value_loss, which line would give a (B, B) array? Would the code
#    crash, or train silently on a wrong loss?
# 3. Why does normalize_rows need the eps, and why max(norm, eps) rather
#    than norm + eps?
