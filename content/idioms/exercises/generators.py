"""Generators."""

from collections.abc import Iterable, Iterator


def batched(items: Iterable, n: int) -> Iterator[list]:
    """Yield consecutive lists of n items; the last one may be shorter.

    list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]
    Raise ValueError if n < 1 (it is fine if the error appears only when
    iteration starts).
    """
    raise NotImplementedError("Write your code here")


def fibonacci() -> Iterator[int]:
    """Yield the Fibonacci numbers forever: 0, 1, 1, 2, 3, 5, 8, ..."""
    raise NotImplementedError("Write your code here")


def read_floats(lines: Iterable[str]) -> Iterator[float]:
    """Yield one float per line. Skip lines that are empty after stripping
    and lines whose first non-space character is "#".

    list(read_floats(["1.5", "", "# note", " 2 "])) == [1.5, 2.0]
    """
    raise NotImplementedError("Write your code here")


def running_mean(xs: Iterable[float]) -> Iterator[float]:
    """Yield the mean of all values seen so far.

    list(running_mean([4, 8, 6])) == [4.0, 6.0, 6.0]
    Use O(1) memory: do not store the values.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. A 50 GB log file has one number per line. Write (in words) the pipeline
#    that prints the final mean using your functions. How much memory does it use?
# 2. What happens if you iterate the same generator object twice? How would a
#    DataLoader-like object allow many epochs over the same data?
# 3. In batched, where exactly is the ValueError raised for n = 0 - at the
#    call or at the first next()? Why?
