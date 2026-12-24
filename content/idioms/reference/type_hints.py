"""Reference solution: type hints."""

from collections.abc import Callable, Iterable, Iterator


def mean_or_none(xs: list[float]) -> float | None:
    """xs: a list of floats. Returns a float, or None for an empty list."""
    return sum(xs) / len(xs) if xs else None


def apply_to_values(table: dict[str, float], func: Callable[[float], float]) -> dict[str, float]:
    """table: a dict from str to float.
    func: a function that takes one float and returns a float.
    Returns a dict from str to float."""
    return {k: func(v) for k, v in table.items()}


def pairs(items: Iterable[str]) -> Iterator[tuple[str, str]]:
    """items: any iterable of str.
    Returns an iterator (it is a generator) of tuples of two str."""
    items = list(items)
    for i in range(len(items) - 1):
        yield items[i], items[i + 1]


def shape_of(matrix: list[list[int]]) -> tuple[int, int]:
    """matrix: a list of lists of int. Returns a tuple of two ints (rows, cols)."""
    return len(matrix), len(matrix[0]) if matrix else 0


# Follow-up questions
# 1. Why is Iterable[str] a better parameter type for `pairs` than list[str]?
# 2. What does a type checker such as mypy catch that the tests above cannot?
# 3. Write the type of a function that takes (logits, labels), two lists of
#    floats, and returns a float.
