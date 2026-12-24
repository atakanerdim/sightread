"""Reference solution: generators."""

from collections.abc import Iterable, Iterator


def batched(items: Iterable, n: int) -> Iterator[list]:
    if n < 1:
        raise ValueError("n must be >= 1")   # raised at the first next(): body runs lazily
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == n:
            yield batch
            batch = []
    if batch:
        yield batch


def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def read_floats(lines: Iterable[str]) -> Iterator[float]:
    for line in lines:
        text = line.strip()
        if text and not text.startswith("#"):
            yield float(text)


def running_mean(xs: Iterable[float]) -> Iterator[float]:
    total = 0.0
    for i, x in enumerate(xs, start=1):
        total += x
        yield total / i
