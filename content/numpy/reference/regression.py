"""Reference solution: linear and logistic regression."""

import numpy as np


class LinearRegression:
    def __init__(self, method: str = "closed_form", lr: float = 0.1, epochs: int = 2000):
        if method not in ("closed_form", "gd"):
            raise ValueError(f"unknown method {method!r}")
        self.method, self.lr, self.epochs = method, lr, epochs

    def fit(self, X: np.ndarray, y: np.ndarray) -> "LinearRegression":
        n, d = X.shape
        if self.method == "closed_form":
            A = np.column_stack([X, np.ones(n)])              # (N, D + 1)
            theta, *_ = np.linalg.lstsq(A, y)
            self.coef_, self.intercept_ = theta[:d], float(theta[d])
            return self
        w, b = np.zeros(d), 0.0
        self.loss_history_ = []
        for _ in range(self.epochs):
            r = X @ w + b - y                                 # (N,) residuals
            self.loss_history_.append(float((r ** 2).mean()))
            w -= self.lr * 2.0 / n * (X.T @ r)                # (D,)
            b -= self.lr * 2.0 / n * r.sum()
        self.coef_, self.intercept_ = w, float(b)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return X @ self.coef_ + self.intercept_


def _softplus(z: np.ndarray) -> np.ndarray:
    return np.maximum(z, 0) + np.log1p(np.exp(-np.abs(z)))


def _sigmoid(z: np.ndarray) -> np.ndarray:
    e = np.exp(-np.abs(z))
    return np.where(z >= 0, 1.0 / (1.0 + e), e / (1.0 + e))


class LogisticRegression:
    def __init__(self, lr: float = 0.1, epochs: int = 2000, l2: float = 0.0):
        self.lr, self.epochs, self.l2 = lr, epochs, l2

    def loss_and_grad(self, w, b, X, y):
        n = X.shape[0]
        z = X @ w + b                                         # (N,) logits
        loss = np.mean(y * _softplus(-z) + (1 - y) * _softplus(z)) + 0.5 * self.l2 * (w @ w)
        err = _sigmoid(z) - y                                 # (N,)
        grad_w = X.T @ err / n + self.l2 * w                  # (D,)
        grad_b = err.mean()
        return float(loss), grad_w, float(grad_b)

    def fit(self, X: np.ndarray, y: np.ndarray) -> "LogisticRegression":
        w, b = np.zeros(X.shape[1]), 0.0
        self.loss_history_ = []
        for _ in range(self.epochs):
            loss, gw, gb = self.loss_and_grad(w, b, X, y)
            self.loss_history_.append(loss)
            w -= self.lr * gw
            b -= self.lr * gb
        self.coef_, self.intercept_ = w, float(b)
        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        return _sigmoid(X @ self.coef_ + self.intercept_)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return (self.predict_proba(X) >= 0.5).astype(int)
