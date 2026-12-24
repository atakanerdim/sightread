"""Reductions."""

import numpy as np


def accuracy(logits: np.ndarray, labels: np.ndarray) -> float:
    """logits (N, C), labels (N,) -> fraction of rows whose argmax equals the label."""
    raise NotImplementedError("Write your code here")


def one_hot(labels: np.ndarray, num_classes: int) -> np.ndarray:
    """labels (N,) int -> (N, num_classes) float32 with a single 1 per row.
    Raise ValueError if any label is outside [0, num_classes)."""
    raise NotImplementedError("Write your code here")


def confusion_matrix(preds: np.ndarray, labels: np.ndarray, num_classes: int) -> np.ndarray:
    """(C, C) int matrix: out[t, p] = how many samples have true class t and
    predicted class p. Hint: one index per pair, t * C + p, then bincount."""
    raise NotImplementedError("Write your code here")


def per_class_recall(cm: np.ndarray) -> np.ndarray:
    """Recall of each class from a confusion matrix: diagonal / row sum.
    A class with no samples gets NaN (do not divide by zero with a warning:
    use np.divide with `where` and an `out` filled with NaN)."""
    raise NotImplementedError("Write your code here")


def cumulative_reward(rewards: np.ndarray) -> np.ndarray:
    """rewards (T,) -> running total (T,): [1, 0, 2] -> [1, 1, 3]."""
    raise NotImplementedError("Write your code here")


def relu_grad(x: np.ndarray) -> np.ndarray:
    """Derivative of ReLU, element-wise: 1.0 where x > 0, else 0.0 (float array)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. For (B, T, C) logits and (B, T) labels, how does accuracy change?
# 2. Why is recall NaN, and not 0, for a class that never appears?
# 3. Why does the bincount trick in confusion_matrix work? What is the
#    largest index it can produce?
