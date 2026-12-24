"""Reference solution: indexing."""

import numpy as np


def clip_outliers(x: np.ndarray, k: float = 3.0) -> np.ndarray:
    mu, sd = x.mean(), x.std()
    return np.clip(x, mu - k * sd, mu + k * sd)        # np.clip returns a new array


def relu_(x: np.ndarray) -> None:
    x[x < 0] = 0                                       # masked assignment writes in place


def gather_rows(logits: np.ndarray, labels: np.ndarray) -> np.ndarray:
    return logits[np.arange(logits.shape[0]), labels]   # (N,)


def count_occurrences(idx: np.ndarray, n: int) -> np.ndarray:
    return np.bincount(idx, minlength=n)              # or: np.add.at(counts, idx, 1)


def top_rows(X: np.ndarray, scores: np.ndarray, k: int) -> np.ndarray:
    order = np.argsort(-scores, kind="stable")        # stable: earlier rows win ties
    return X[order[:k]]                               # fancy indexing -> copy
