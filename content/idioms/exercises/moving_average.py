"""Moving average over a stream."""

from collections.abc import Iterable, Iterator


def moving_average(stream: Iterable[float], window: int) -> Iterator[float]:
    """Yield, after each value of the stream, the mean of the last `window` values.

    Until `window` values have arrived, average the ones seen so far.
    list(moving_average([1, 2, 3, 4], 2)) == [1.0, 1.5, 2.5, 3.5]
    list(moving_average([2, 4], 10)) == [2.0, 3.0]
    A window below 1 raises ValueError. The stream may be any iterable,
    including one that never ends; do not read it all at once.
    """
    raise NotImplementedError("Write your code here")
