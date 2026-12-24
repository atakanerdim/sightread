"""Reference solution: lists and slicing."""


def rotate(items: list, k: int) -> list:
    if not items:
        return []
    k = k % len(items)          # handles k > len and negative k
    return items[-k:] + items[:-k] if k else items[:]


def chunk(items: list, size: int) -> list[list]:
    if size <= 0:
        raise ValueError(f"size must be positive, got {size}")
    pieces = []
    for start in range(0, len(items), size):
        pieces.append(items[start:start + size])
    return pieces


def second_largest(nums: list[float]) -> float:
    first = second = None
    for x in nums:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    if second is None:
        raise ValueError("need at least two distinct values")
    return second
