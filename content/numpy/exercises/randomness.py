"""Random numbers."""

import numpy as np


def shuffle_together(X: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Return X and y shuffled with the SAME permutation (copies; inputs unchanged).
    Raise ValueError if len(X) != len(y)."""
    raise NotImplementedError("Write your code here")


def train_test_split(X: np.ndarray, y: np.ndarray, test_frac: float, rng: np.random.Generator):
    """Shuffle, then put round(n * test_frac) samples in the test set.
    Return (X_train, X_test, y_train, y_test). 0 <= test_frac <= 1 else ValueError."""
    raise NotImplementedError("Write your code here")


def bootstrap_indices(n: int, n_boot: int, rng: np.random.Generator) -> np.ndarray:
    """(n_boot, n) int array: each row is n indices drawn WITH replacement from 0..n-1."""
    raise NotImplementedError("Write your code here")


def init_weights(fan_in: int, fan_out: int, rng: np.random.Generator) -> np.ndarray:
    """He (Kaiming) normal initialization: (fan_in, fan_out) float32 with
    mean 0 and standard deviation sqrt(2 / fan_in)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why pass an rng into every function instead of seeding once at the top?
# 2. Why He initialization for ReLU networks (std sqrt(2/fan_in)), and Xavier
#    (sqrt(1/fan_in) or sqrt(2/(fan_in+fan_out))) for tanh?
# 3. What is a bootstrap sample used for?
