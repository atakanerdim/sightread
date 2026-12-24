"""Indexing."""

import numpy as np


def clip_outliers(x: np.ndarray, k: float = 3.0) -> np.ndarray:
    """Return a NEW array in which values below mean - k*std are set to that
    bound and values above mean + k*std are set to that bound (mean and std
    over the whole array, np.std with its default ddof=0). x must not change.
    """
    raise NotImplementedError("Write your code here")


def relu_(x: np.ndarray) -> None:
    """IN PLACE: set the negative entries of x to 0 (the trailing underscore
    is PyTorch's naming convention for in-place operations). Return None."""
    raise NotImplementedError("Write your code here")


def gather_rows(logits: np.ndarray, labels: np.ndarray) -> np.ndarray:
    """logits (N, C), labels (N,) int -> (N,): logits[i, labels[i]] for every i."""
    raise NotImplementedError("Write your code here")


def count_occurrences(idx: np.ndarray, n: int) -> np.ndarray:
    """counts (n,) int: how many times each value 0..n-1 appears in idx.
    Duplicates must be counted: count_occurrences(np.array([0, 0, 2]), 3) -> [2, 0, 1].
    (counts[idx] += 1 does NOT do that - see ex501 q14.)"""
    raise NotImplementedError("Write your code here")


def top_rows(X: np.ndarray, scores: np.ndarray, k: int) -> np.ndarray:
    """Rows of X (N, D) with the k highest scores (N,), highest first -> (k, D).
    Ties: the row that comes first in X wins. The result must be a copy."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Which of your functions return views and which return copies? Why does
#    clip_outliers need an explicit copy?
# 2. Why is np.where(mask, x, 0) safer than x * mask in masked computations?
# 3. How did you make the tie-breaking in top_rows deterministic?
