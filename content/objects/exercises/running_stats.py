"""Running statistics."""


class RunningStats:
    """Running count, mean and variance of a stream of numbers.

    - Class attribute `created`: how many RunningStats objects have been made.
    - Instance attributes: `count` (int), `mean` (float). Keep m2 in `_m2`.
    """

    created = 0

    def __init__(self) -> None:
        raise NotImplementedError("Write your code here")

    def update(self, x: float) -> None:
        """Add one value."""
        raise NotImplementedError("Write your code here")

    def update_many(self, xs) -> "RunningStats":
        """Add every value of an iterable and return self (so calls can be chained)."""
        raise NotImplementedError("Write your code here")

    def variance(self, ddof: int = 0) -> float:
        """Population variance for ddof=0, sample variance for ddof=1.
        Raise ValueError if count - ddof <= 0."""
        raise NotImplementedError("Write your code here")

    def std(self, ddof: int = 0) -> float:
        """Square root of variance(ddof)."""
        raise NotImplementedError("Write your code here")

    def merge(self, other: "RunningStats") -> "RunningStats":
        """Return a NEW RunningStats equal to having seen both streams.
        Neither self nor other changes. (This is how statistics computed on
        several GPUs or data shards are combined.)

            n = n_a + n_b
            delta = mean_b - mean_a
            mean = mean_a + delta * n_b / n
            m2 = m2_a + m2_b + delta**2 * n_a * n_b / n
        If one side is empty, the result equals the other side.
        """
        raise NotImplementedError("Write your code here")

    def __repr__(self) -> str:
        """For example: RunningStats(count=3, mean=2.0)"""
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is `created` a class attribute but `count` an instance attribute?
#    What would go wrong if count were a class attribute?
# 2. Explain in two sentences why mean(x**2) - mean(x)**2 fails for values
#    around 1e9 in float64.
# 3. RL libraries normalise observations with such running statistics. Why
#    must the statistics be frozen (no more updates) during evaluation?
