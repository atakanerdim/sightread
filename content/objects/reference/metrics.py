"""Reference solution: inheritance and abstract classes."""

from abc import ABC, abstractmethod


class Metric(ABC):
    name: str = "metric"

    def __init__(self) -> None:
        self.reset()

    @abstractmethod
    def reset(self) -> None: ...

    @abstractmethod
    def update(self, preds, targets) -> None: ...

    @abstractmethod
    def compute(self) -> float: ...

    def __call__(self, preds, targets):
        self.update(preds, targets)
        return self.compute()


def _check_lengths(preds, targets) -> None:
    if len(preds) != len(targets):
        raise ValueError(f"len(preds)={len(preds)} != len(targets)={len(targets)}")


class Accuracy(Metric):
    name = "accuracy"

    def reset(self) -> None:
        self.correct = 0
        self.total = 0

    def update(self, preds, targets) -> None:
        _check_lengths(preds, targets)
        self.correct += sum(p == t for p, t in zip(preds, targets))
        self.total += len(targets)

    def compute(self) -> float:
        if self.total == 0:
            raise ValueError("no samples seen")
        return self.correct / self.total


class MeanAbsoluteError(Metric):
    name = "mae"

    def reset(self) -> None:
        self.abs_sum = 0.0
        self.total = 0

    def update(self, preds, targets) -> None:
        _check_lengths(preds, targets)
        self.abs_sum += sum(abs(p - t) for p, t in zip(preds, targets))
        self.total += len(targets)

    def compute(self) -> float:
        if self.total == 0:
            raise ValueError("no samples seen")
        return self.abs_sum / self.total


class MetricCollection:
    def __init__(self, *metrics: Metric) -> None:
        names = [m.name for m in metrics]
        if len(set(names)) != len(names):
            raise ValueError(f"duplicate metric names: {names}")
        self.metrics = list(metrics)

    def update(self, preds, targets) -> None:
        for m in self.metrics:
            m.update(preds, targets)

    def compute(self) -> dict[str, float]:
        return {m.name: m.compute() for m in self.metrics}

    def reset(self) -> None:
        for m in self.metrics:
            m.reset()
