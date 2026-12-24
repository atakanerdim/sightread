"""Reference solution: properties and class methods."""


class StepSchedule:
    def __init__(self, base_lr: float, step_size: int, gamma: float = 0.1):
        self.base_lr = base_lr                 # goes through the setter: validated
        if not isinstance(step_size, int) or step_size < 1:
            raise ValueError(f"step_size must be an int >= 1, got {step_size!r}")
        if not 0 < gamma <= 1:
            raise ValueError(f"gamma must be in (0, 1], got {gamma}")
        self.step_size = step_size
        self.gamma = gamma

    @property
    def base_lr(self) -> float:
        return self._base_lr

    @base_lr.setter
    def base_lr(self, value: float) -> None:
        if not self.is_valid_lr(value):
            raise ValueError(f"invalid learning rate {value}")
        self._base_lr = value

    @property
    def decays(self) -> bool:
        return self.gamma < 1

    def __call__(self, step: int) -> float:
        if step < 0:
            raise ValueError("step must be >= 0")
        return self.base_lr * self.gamma ** (step // self.step_size)

    @classmethod
    def constant(cls, lr: float) -> "StepSchedule":
        return cls(lr, step_size=1, gamma=1.0)

    @classmethod
    def from_dict(cls, d: dict) -> "StepSchedule":
        return cls(d["base_lr"], d["step_size"], d.get("gamma", 0.1))

    @staticmethod
    def is_valid_lr(lr: float) -> bool:
        return 0 < lr <= 10
