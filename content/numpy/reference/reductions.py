"""Reference solution: reductions."""

import numpy as np


def accuracy(logits: np.ndarray, labels: np.ndarray) -> float:
    return float((logits.argmax(axis=1) == labels).mean())


def one_hot(labels: np.ndarray, num_classes: int) -> np.ndarray:
    if labels.size and (labels.min() < 0 or labels.max() >= num_classes):
        raise ValueError("label out of range")
    return np.eye(num_classes, dtype=np.float32)[labels]          # (N, C)


def confusion_matrix(preds: np.ndarray, labels: np.ndarray, num_classes: int) -> np.ndarray:
    flat = labels * num_classes + preds                             # (N,) in [0, C*C)
    return np.bincount(flat, minlength=num_classes * num_classes).reshape(num_classes, num_classes)


def per_class_recall(cm: np.ndarray) -> np.ndarray:
    support = cm.sum(axis=1)                                        # (C,)
    out = np.full(cm.shape[0], np.nan)
    np.divide(np.diag(cm), support, out=out, where=support > 0)
    return out


def cumulative_reward(rewards: np.ndarray) -> np.ndarray:
    return np.cumsum(rewards)


def relu_grad(x: np.ndarray) -> np.ndarray:
    return (x > 0).astype(float)
