"""Reference solution: standard library."""

import datetime
import random
import statistics


def mean_and_stdev(values: list[float]) -> tuple[float, float]:
    # statistics.stdev raises StatisticsError (a ValueError subclass) for < 2 values
    return statistics.mean(values), statistics.stdev(values)


def shuffled(items: list, seed: int) -> list:
    copy = list(items)
    random.Random(seed).shuffle(copy)
    return copy


def days_between(start: str, end: str) -> int:
    d0 = datetime.date.fromisoformat(start)
    d1 = datetime.date.fromisoformat(end)
    return (d1 - d0).days
