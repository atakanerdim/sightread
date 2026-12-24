"""Linear algebra."""

import numpy as np


def solve_system(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Solve A x = b for a square, invertible A. b may be (n,) or (n, k)."""
    raise NotImplementedError("Write your code here")


def fit_line(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Least-squares fit of y = a + b * x. Return (a, b) as Python floats.
    Build the design matrix [1, x] and use np.linalg.lstsq."""
    raise NotImplementedError("Write your code here")


def cosine_similarity_matrix(A: np.ndarray, B: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    """A (N, D), B (M, D) -> (N, M) cosine similarities. A zero row gives 0."""
    raise NotImplementedError("Write your code here")


def project_onto(v: np.ndarray, U: np.ndarray) -> np.ndarray:
    """Orthogonal projection of v (D,) onto the column space of U (D, k),
    whose columns are ORTHONORMAL: U @ (U.T @ v)."""
    raise NotImplementedError("Write your code here")


def is_positive_semidefinite(S: np.ndarray, tol: float = 1e-10) -> bool:
    """True if the symmetric matrix S has no eigenvalue below -tol.
    Use np.linalg.eigvalsh (for symmetric matrices)."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is np.linalg.solve preferred over inv(A) @ b?
# 2. Every covariance matrix is positive semidefinite. Why? When can a
#    covariance computed in float32 fail your check, and what would you do?
# 3. Where does cosine similarity appear in ML systems?
