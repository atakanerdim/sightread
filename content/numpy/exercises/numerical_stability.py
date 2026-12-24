"""Numerical stability."""

import numpy as np


def logsumexp(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """log(sum(exp(x))) along `axis` (that axis is removed), computed stably:
    m + log(sum(exp(x - m))) with m the max along the axis."""
    raise NotImplementedError("Write your code here")


def sigmoid(z: np.ndarray) -> np.ndarray:
    """1 / (1 + exp(-z)) without overflow for large negative z.
    Hint: for z < 0 use exp(z) / (1 + exp(z)); np.where evaluates both
    branches, so compute exp of -|z| only."""
    raise NotImplementedError("Write your code here")


def softplus(z: np.ndarray) -> np.ndarray:
    """log(1 + exp(z)), stable: max(z, 0) + log1p(exp(-|z|))."""
    raise NotImplementedError("Write your code here")


def bce_with_logits(z: np.ndarray, y: np.ndarray) -> float:
    """Mean binary cross-entropy from logits z and targets y in {0, 1}:
    -[y log sigmoid(z) + (1 - y) log(1 - sigmoid(z))]. Use the identities
    log sigmoid(z) = -softplus(-z) and log(1 - sigmoid(z)) = -softplus(z)."""
    raise NotImplementedError("Write your code here")


def running_total(x: np.ndarray) -> np.ndarray:
    """Cumulative sum of x (for example rewards or per-step losses), returned
    as float64 and ACCUMULATED in float64. A float32 running sum of ten
    million 0.1's ends near 1 087 937 instead of 1 000 000: once the total is
    large, adding 0.1 is mostly rounded away. (np.sum and np.mean are safer
    than a running sum because NumPy adds pairwise, but cumsum cannot.)"""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. PyTorch has both BCELoss (takes probabilities) and BCEWithLogitsLoss
#    (takes logits). Which one should you use, and why?
# 2. Why does log1p(t) exist when you could write log(1 + t)?
# 3. Show with numbers why the naive sigmoid overflows for z = -1000 while
#    the result itself (about 0) is perfectly representable.
# 4. running_total: why is float32 fine for the model's weights but risky for
#    a long running sum?
