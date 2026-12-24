"""Array basics."""

import numpy as np


def normalize_image(img: np.ndarray) -> np.ndarray:
    """uint8 image (any shape) with values 0..255 -> float32 array in [0, 1].
    The input must not change.  normalize_image(np.array([0, 255], np.uint8)) -> [0., 1.]
    """
    raise NotImplementedError("Write your code here")


def matlab_reshape(x: np.ndarray, shape: tuple[int, ...]) -> np.ndarray:
    """Reshape exactly like MATLAB's reshape(x, shape) does (column-major).
    matlab_reshape(np.arange(6), (2, 3)) -> [[0, 2, 4], [1, 3, 5]]
    """
    raise NotImplementedError("Write your code here")


def matlab_colon(A: np.ndarray) -> np.ndarray:
    """The NumPy version of MATLAB's A(:) as a 1-D array (column by column).
    matlab_colon(np.array([[1, 2], [3, 4]])) -> [1, 3, 2, 4]
    """
    raise NotImplementedError("Write your code here")


def to_column(v: np.ndarray) -> np.ndarray:
    """(n,) -> (n, 1). Raise ValueError if v is not 1-D."""
    raise NotImplementedError("Write your code here")


def batch_flatten(x: np.ndarray) -> np.ndarray:
    """(B, d1, d2, ...) -> (B, d1 * d2 * ...). Do not copy the data when x is
    contiguous (reshape returns a view then). Works for B = 0 too."""
    raise NotImplementedError("Write your code here")


def channels_last_to_first(img: np.ndarray) -> np.ndarray:
    """(H, W, C) -> (C, H, W), as PyTorch expects images. Return a VIEW (no copy)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why must you convert uint8 images to float before computing a mean?
# 2. batch_flatten: how did you handle B = 0? (Hint: reshape(B, -1) and an
#    empty array.)
# 3. When does reshape have to copy? (Hint: what does .T do to the memory order?)
