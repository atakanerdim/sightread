"""Softmax and cross-entropy."""

import numpy as np


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """Softmax along `axis`, for any shape. Stable for logits like 1000."""
    raise NotImplementedError("Write your code here")


def logsumexp(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """log(sum(exp(x))) along `axis`, computed stably; that axis is removed."""
    raise NotImplementedError("Write your code here")


def cross_entropy(logits: np.ndarray, labels: np.ndarray) -> float:
    """Mean negative log-likelihood: logits (N, C), labels (N,) ints -> float.
    Stable for extreme logits: never compute log(softmax(x))."""
    raise NotImplementedError("Write your code here")
