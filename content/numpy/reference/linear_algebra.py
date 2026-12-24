"""Reference solution: linear algebra."""

import numpy as np


def solve_system(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    return np.linalg.solve(A, b)


def fit_line(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    X = np.column_stack([np.ones_like(x, dtype=float), x])     # (N, 2)
    (a, b), *_ = np.linalg.lstsq(X, y)
    return float(a), float(b)


def cosine_similarity_matrix(A: np.ndarray, B: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    An = A / np.maximum(np.linalg.norm(A, axis=1, keepdims=True), eps)   # (N, D)
    Bn = B / np.maximum(np.linalg.norm(B, axis=1, keepdims=True), eps)   # (M, D)
    return An @ Bn.T                                                     # (N, M)


def project_onto(v: np.ndarray, U: np.ndarray) -> np.ndarray:
    return U @ (U.T @ v)                                                 # (D,)


def is_positive_semidefinite(S: np.ndarray, tol: float = 1e-10) -> bool:
    return bool(np.linalg.eigvalsh(S).min() >= -tol)
