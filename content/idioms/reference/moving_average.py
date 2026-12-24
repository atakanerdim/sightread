"""Reference solution: moving average over a stream."""

from collections import deque
from collections.abc import Iterable, Iterator


def moving_average(stream: Iterable[float], window: int) -> Iterator[float]:
    if window < 1:
        raise ValueError("window must be >= 1")
    buf: deque[float] = deque(maxlen=window)
    total = 0.0
    for x in stream:
        if len(buf) == window:
            total -= buf[0]           # value about to be evicted
        buf.append(x)
        total += x
        yield total / len(buf)


def _self_test() -> None:
    assert list(moving_average([1, 2, 3, 4], 2)) == [1.0, 1.5, 2.5, 3.5]
    assert list(moving_average([5, 7], 1)) == [5.0, 7.0]
    assert list(moving_average([], 3)) == []
    assert list(moving_average([2, 4], 10)) == [2.0, 3.0]
    try:
        list(moving_average([1], 0))
        assert False, "expected ValueError"
    except ValueError:
        pass


if __name__ == "__main__":
    _self_test()
    print("ok")
