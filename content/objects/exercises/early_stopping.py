"""Early stopping."""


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
        raise NotImplementedError("Write your code here")

    def reset(self) -> None:
        raise NotImplementedError("Write your code here")

    def step(self, value: float) -> bool:
        raise NotImplementedError("Write your code here")

    def should_stop(self) -> bool:
        raise NotImplementedError("Write your code here")
