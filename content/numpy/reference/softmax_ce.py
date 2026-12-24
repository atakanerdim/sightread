"""Reference solution: softmax and cross-entropy."""

import math

import numpy as np


def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    z = x - x.max(axis=axis, keepdims=True)       # shift: exp never overflows
    e = np.exp(z)
    return e / e.sum(axis=axis, keepdims=True)


def logsumexp(x: np.ndarray, axis: int = -1) -> np.ndarray:
    m = x.max(axis=axis, keepdims=True)
    return (m + np.log(np.exp(x - m).sum(axis=axis, keepdims=True))).squeeze(axis)


def cross_entropy(logits: np.ndarray, labels: np.ndarray) -> float:
    """logits: (N, C), labels: (N,) int -> mean NLL, stable."""
    lse = logsumexp(logits, axis=1)                         # (N,)
    correct = logits[np.arange(len(labels)), labels]        # (N,) gather
    return float((lse - correct).mean())


def _self_test() -> None:
    x = np.array([[1.0, 2.0, 3.0], [0.0, 0.0, 0.0]])
    p = softmax(x)
    assert np.allclose(p.sum(axis=1), 1.0)
    assert np.allclose(softmax(x + 100.0), p)                                   # shift invariance
    with np.errstate(over="raise"):
        assert np.isfinite(softmax(np.array([1000.0, 0.0]))).all()              # large logits
        assert math.isclose(float(logsumexp(np.array([1000.0, 1000.0]))), 1000 + math.log(2))
    assert math.isclose(cross_entropy(np.zeros((4, 5)), np.array([0, 1, 2, 3])), math.log(5))
    assert cross_entropy(np.array([[100.0, 0.0]]), np.array([0])) < 1e-6         # confident and right
    assert math.isclose(cross_entropy(np.array([[0.0, 100.0]]), np.array([0])), 100.0, rel_tol=1e-6)


if __name__ == "__main__":
    _self_test()
    print("ok")
