"""Reference solution: running statistics."""

import math


class RunningStats:
    created = 0

    def __init__(self) -> None:
        self.count = 0
        self.mean = 0.0
        self._m2 = 0.0
        RunningStats.created += 1          # not self.created += 1 (that would shadow it)

    def update(self, x: float) -> None:
        self.count += 1
        delta = x - self.mean
        self.mean += delta / self.count
        self._m2 += delta * (x - self.mean)

    def update_many(self, xs) -> "RunningStats":
        for x in xs:
            self.update(x)
        return self

    def variance(self, ddof: int = 0) -> float:
        if self.count - ddof <= 0:
            raise ValueError(f"need more than {ddof} values, have {self.count}")
        return self._m2 / (self.count - ddof)

    def std(self, ddof: int = 0) -> float:
        return math.sqrt(self.variance(ddof))

    def merge(self, other: "RunningStats") -> "RunningStats":
        out = RunningStats()
        n = self.count + other.count
        if n == 0:
            return out
        delta = other.mean - self.mean
        out.count = n
        out.mean = self.mean + delta * other.count / n
        out._m2 = self._m2 + other._m2 + delta * delta * self.count * other.count / n
        return out

    def __repr__(self) -> str:
        return f"RunningStats(count={self.count}, mean={self.mean})"
