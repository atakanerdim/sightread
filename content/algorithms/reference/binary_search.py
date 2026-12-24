"""Reference solution: binary search."""


def _first_true(lo: int, hi: int, pred) -> int:
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def lower_bound(nums: list[int], target: int) -> int:
    return _first_true(0, len(nums), lambda i: nums[i] >= target)


def int_sqrt(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    # first r whose square exceeds n, minus one
    return _first_true(0, n + 2, lambda r: r * r > n) - 1


def min_ship_capacity(weights: list[int], days: int) -> int:
    def can_ship(cap: int) -> bool:
        used, load = 1, 0
        for w in weights:
            if load + w > cap:
                used += 1
                load = 0
            load += w
        return used <= days

    return _first_true(max(weights), sum(weights) + 1, can_ship)
