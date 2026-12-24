"""Linear and logistic regression."""

import numpy as np


class LinearRegression:
    """y ~ X @ coef_ + intercept_, minimizing mean squared error.

    LinearRegression(method="closed_form")  -> np.linalg.lstsq on [X, 1]
    LinearRegression(method="gd", lr=0.1, epochs=2000) -> full-batch gradient
        descent from zeros; store the loss of every epoch in loss_history_.
    Any other method -> ValueError.
    After fit: coef_ (D,), intercept_ (Python float).
    """

    def __init__(self, method: str = "closed_form", lr: float = 0.1, epochs: int = 2000):
        raise NotImplementedError("Write your code here")


class LogisticRegression:
    """Binary logistic regression trained with full-batch gradient descent.

    LogisticRegression(lr=0.1, epochs=2000, l2=0.0)
    - loss_and_grad(w, b, X, y) -> (loss, grad_w, grad_b): the mean binary
      cross-entropy (computed stably from logits, see ex509) plus
      0.5 * l2 * ||w||^2, and its exact gradients.
    - fit(X, y): y in {0, 1}; start from zeros; record loss_history_; return self.
    - predict_proba(X) -> (N,) probabilities; predict(X) -> (N,) ints, 1 if
      probability >= 0.5.
    After fit: coef_ (D,), intercept_ (Python float).
    """

    def __init__(self, lr: float = 0.1, epochs: int = 2000, l2: float = 0.0):
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Derive grad_w for logistic regression in one line. Why does it have the
#    same form, X.T @ (pred - y) / N, as for linear regression?
# 2. The tests check your gradient with finite differences. Explain that
#    check and why it uses float64 and a small eps such as 1e-6.
# 3. When would you choose gradient descent over the closed form for linear
#    regression? What does standardizing the features do to convergence?
