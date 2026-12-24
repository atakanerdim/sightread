"""Reference solution: random numbers."""

import numpy as np


def shuffle_together(X: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    if len(X) != len(y):
        raise ValueError("X and y must have the same length")
    perm = rng.permutation(len(X))
    return X[perm], y[perm]                     # fancy indexing -> copies


def train_test_split(X: np.ndarray, y: np.ndarray, test_frac: float, rng: np.random.Generator):
    if not 0 <= test_frac <= 1:
        raise ValueError("test_frac must be in [0, 1]")
    Xs, ys = shuffle_together(X, y, rng)
    n_test = round(len(X) * test_frac)
    n_train = len(X) - n_test
    return Xs[:n_train], Xs[n_train:], ys[:n_train], ys[n_train:]


def bootstrap_indices(n: int, n_boot: int, rng: np.random.Generator) -> np.ndarray:
    return rng.integers(0, n, size=(n_boot, n))


def init_weights(fan_in: int, fan_out: int, rng: np.random.Generator) -> np.ndarray:
    return (rng.standard_normal((fan_in, fan_out)) * np.sqrt(2.0 / fan_in)).astype(np.float32)
