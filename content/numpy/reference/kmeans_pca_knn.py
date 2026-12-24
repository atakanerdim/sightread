"""Reference solution: k-means, PCA and k-NN."""

import numpy as np


def _sq_dists(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    return ((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)       # (N, K)


def kmeans(X: np.ndarray, k: int, rng: np.random.Generator, n_iter: int = 100) -> tuple[np.ndarray, np.ndarray]:
    centers = X[rng.choice(len(X), size=k, replace=False)].astype(float)   # (k, D)
    labels = np.full(len(X), -1)
    for _ in range(n_iter):
        new_labels = _sq_dists(X, centers).argmin(axis=1)         # (N,)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        one_hot = np.eye(k)[labels]                               # (N, k)
        counts = one_hot.sum(axis=0)                              # (k,)
        sums = one_hot.T @ X                                      # (k, D)
        filled = counts > 0
        centers[filled] = sums[filled] / counts[filled, None]     # empty clusters keep their center
    return centers, labels


def inertia(X: np.ndarray, centers: np.ndarray, labels: np.ndarray) -> float:
    return float(((X - centers[labels]) ** 2).sum())


class PCA:
    def __init__(self, n_components: int):
        self.n_components = n_components

    def fit(self, X: np.ndarray) -> "PCA":
        n, d = X.shape
        if not 1 <= self.n_components <= min(n, d):
            raise ValueError("n_components must be in [1, min(N, D)]")
        self.mean_ = X.mean(axis=0)
        _, S, Vt = np.linalg.svd(X - self.mean_, full_matrices=False)    # S sorted descending
        self.components_ = Vt[: self.n_components]                         # (k, D)
        self.explained_variance_ = S[: self.n_components] ** 2 / (n - 1)
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        return (X - self.mean_) @ self.components_.T                       # (N, k)

    def inverse_transform(self, Z: np.ndarray) -> np.ndarray:
        return Z @ self.components_ + self.mean_                           # (N, D)


def knn_predict(X_train: np.ndarray, y_train: np.ndarray, X_query: np.ndarray, k: int) -> np.ndarray:
    d = _sq_dists(X_query, X_train)                                         # (Q, N)
    nearest = np.argpartition(d, kth=k - 1, axis=1)[:, :k]                  # (Q, k)
    votes = y_train[nearest]                                                # (Q, k)
    n_classes = int(y_train.max()) + 1
    counts = np.zeros((len(X_query), n_classes), dtype=int)
    np.add.at(counts, (np.arange(len(X_query))[:, None], votes), 1)         # scatter-add votes
    return counts.argmax(axis=1)                                            # ties -> smallest label
