"""Standard library."""

import datetime
import random
import statistics


def mean_and_stdev(values: list[float]) -> tuple[float, float]:
    """Return (mean, sample standard deviation) of values.

    mean_and_stdev([2, 4, 4, 4, 5, 5, 7, 9]) == (5.0, 2.138...)
    Raise ValueError if there are fewer than two values. (Check what
    statistics.stdev raises in that case - you may not need your own check.)
    """
    raise NotImplementedError("Write your code here")


def shuffled(items: list, seed: int) -> list:
    """Return a NEW shuffled copy of items. The input must not change.

    - The same seed always gives the same order (reproducible experiments).
    - It must NOT touch Python's global random state: code elsewhere that
      called random.seed(...) must get the same numbers whether or not
      shuffled() was called in between. Use a private random.Random(seed).
    """
    raise NotImplementedError("Write your code here")


def days_between(start: str, end: str) -> int:
    """Return the number of days from start to end (dates as "YYYY-MM-DD").

    days_between("2026-12-01", "2026-12-31") == 30
    days_between("2026-12-31", "2026-12-01") == -30
    A malformed date raises ValueError (datetime does that for you).
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why should a library function use its own random.Random(seed) instead of
#    calling random.seed(seed)? What breaks in a training script otherwise?
# 2. statistics.stdev divides by n - 1, statistics.pstdev by n. When is
#    each one the right choice? (NumPy's np.std uses n by default.)
# 3. You named your own file random.py. What happens when you `import random`?
