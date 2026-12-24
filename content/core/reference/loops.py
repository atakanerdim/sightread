"""Reference solution: loops."""


def running_max(nums: list[float]) -> list[float]:
    result = []
    current = None
    for x in nums:
        if current is None or x > current:
            current = x
        result.append(current)
    return result


def pair_up(names: list[str], scores: list[int]) -> list[str]:
    lines = []
    for name, score in zip(names, scores, strict=True):   # strict raises ValueError
        lines.append(f"{name}: {score}")
    return lines


def first_index_above(nums: list[float], threshold: float) -> int:
    for i, x in enumerate(nums):
        if x > threshold:
            return i
    return -1


def collatz_steps(n: int) -> int:
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps
