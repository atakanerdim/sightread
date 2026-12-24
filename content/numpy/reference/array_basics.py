"""Reference solution: array basics."""

import numpy as np


def normalize_image(img: np.ndarray) -> np.ndarray:
    return img.astype(np.float32) / np.float32(255.0)       # astype copies; float32 kept


def matlab_reshape(x: np.ndarray, shape: tuple[int, ...]) -> np.ndarray:
    return np.reshape(x, shape, order="F")


def matlab_colon(A: np.ndarray) -> np.ndarray:
    return A.ravel(order="F")


def to_column(v: np.ndarray) -> np.ndarray:
    if v.ndim != 1:
        raise ValueError(f"expected a 1-D array, got shape {v.shape}")
    return v[:, None]                                        # (n, 1)


def batch_flatten(x: np.ndarray) -> np.ndarray:
    return x.reshape(x.shape[0], int(np.prod(x.shape[1:])))  # -1 fails when B == 0


def channels_last_to_first(img: np.ndarray) -> np.ndarray:
    return img.transpose(2, 0, 1)                            # (H, W, C) -> (C, H, W), a view
