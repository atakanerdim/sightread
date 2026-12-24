"""Reference solution: early stopping."""


class EarlyStopping:
    """Stop training when the monitored value stops improving.

    EarlyStopping(patience=3, mode="min", min_delta=0.0)
    - mode="min": lower is better (a loss); mode="max": higher is better
      (an accuracy). Any other mode -> ValueError.
    - An improvement means value < best - min_delta (mode "min") or
      value > best + min_delta (mode "max"). The first value is always an
      improvement.
    - step(value) is called once per epoch. It updates `best` on an
      improvement, and returns True when there has been NO improvement for
      `patience` consecutive epochs (then training should stop).
      With patience=2 and losses 1.0, 1.0, 1.0: step returns False, False, True.
    - An improvement resets the count of bad epochs to zero.
    - best is None before the first step. reset() restores the initial state.
    """

    def __init__(self, patience: int = 3, mode: str = "min", min_delta: float = 0.0):
        if mode not in ("min", "max"):
            raise ValueError(f"mode must be 'min' or 'max', got {mode!r}")
        self.patience = patience
        self.mode = mode
        self.min_delta = min_delta
        self.reset()

    def reset(self) -> None:
        self.best = None
        self.bad_epochs = 0

    def _improved(self, value: float) -> bool:
        if self.best is None:
            return True
        if self.mode == "min":
            return value < self.best - self.min_delta
        return value > self.best + self.min_delta

    def step(self, value: float) -> bool:
        if self._improved(value):
            self.best = value
            self.bad_epochs = 0
        else:
            self.bad_epochs += 1
        return self.should_stop()

    def should_stop(self) -> bool:
        return self.bad_epochs >= self.patience


# Bugs found (one line each):
# 1.
# 2.
# 3.
#
# Follow-up questions
# 1. Which of the three bugs would a test with a steadily falling loss miss?
# 2. Early stopping on the validation set uses that set for a decision.
#    What does that mean for the validation score you report?
# 3. What should the training loop restore when early stopping triggers?
