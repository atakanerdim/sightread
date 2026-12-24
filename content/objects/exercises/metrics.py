"""Inheritance and abstract classes."""

from abc import ABC, abstractmethod


class Metric(ABC):
    """Abstract base class.

    - Subclasses must set a class attribute `name` (str) and implement the
      three abstract methods reset(), update(preds, targets), compute().
    - __init__ calls self.reset(), so a new metric starts empty.
    - Calling the metric, m(preds, targets), runs update and returns compute().
    - Metric() itself cannot be instantiated (abstract).
    """

    name: str = "metric"

    def __init__(self) -> None:
        raise NotImplementedError("Write your code here")

    # declare reset, update and compute as abstract methods here

    def __call__(self, preds, targets):
        raise NotImplementedError("Write your code here")


class Accuracy(Metric):
    """name = "accuracy". preds and targets are equal-length lists of labels.
    compute() = correct / total over everything seen since reset().
    update with different lengths -> ValueError; compute() with nothing seen -> ValueError."""


class MeanAbsoluteError(Metric):
    """name = "mae". compute() = mean of |pred - target| over everything seen.
    Same error rules as Accuracy."""


class MetricCollection:
    """Composition, not inheritance: holds several metrics.

    MetricCollection(Accuracy(), MeanAbsoluteError())
    - update(preds, targets) updates every metric.
    - compute() -> {metric.name: value, ...}
    - reset() resets every metric.
    - Two metrics with the same name -> ValueError in __init__.
    """

    def __init__(self, *metrics: Metric) -> None:
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why does Metric.__init__ call self.reset() instead of setting the
#    counters itself? (Hint: which class knows which counters exist?)
# 2. MetricCollection holds metrics but is not a Metric. Why is composition
#    better here than making it inherit from Metric?
# 3. In distributed training each GPU has its own Accuracy. How would you
#    combine them correctly - average the accuracies, or something else?
