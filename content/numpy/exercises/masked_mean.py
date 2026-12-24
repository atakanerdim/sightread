"""A masked mean."""

import numpy as np


def masked_mean(x: np.ndarray, mask: np.ndarray, empty_value: float = 0.0) -> np.ndarray:
    """Mean of each row of x over the positions where mask is true.

    x (B, T) float, mask (B, T) bool or 0/1 -> (B,).
    Padding positions may contain NaN or inf and must not affect the result.
    A row with no valid entry returns empty_value.
    No Python loops.
    """
    raise NotImplementedError("Write your code here")
