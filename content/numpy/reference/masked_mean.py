"""Reference solution: a masked mean."""

import numpy as np


def masked_mean(x: np.ndarray, mask: np.ndarray, empty_value: float = 0.0) -> np.ndarray:
    mask = mask.astype(bool)
    total = np.where(mask, x, 0.0).sum(axis=1)       # (B,)  NaN in padding is safe
    count = mask.sum(axis=1)                          # (B,)
    out = np.full(x.shape[0], empty_value, dtype=np.result_type(x.dtype, np.float32))
    np.divide(total, count, out=out, where=count > 0)
    return out


def _self_test() -> None:
    x = np.array([[1.0, 2.0, 3.0], [4.0, 0.0, 0.0]])
    m = np.array([[True, True, False], [True, False, False]])
    assert np.allclose(masked_mean(x, m), [1.5, 4.0])
    x_nan = np.array([[1.0, np.nan], [2.0, 4.0]])
    assert np.allclose(masked_mean(x_nan, np.array([[1, 0], [1, 1]])), [1.0, 3.0])   # NaN in padding, 0/1 mask
    empty = masked_mean(np.array([[5.0, 6.0]]), np.array([[False, False]]), empty_value=-1.0)
    assert empty.tolist() == [-1.0]                                                    # fully masked row
    assert masked_mean(np.zeros((0, 3)), np.zeros((0, 3), bool)).shape == (0,)


if __name__ == "__main__":
    _self_test()
    print("ok")
