"""Reference solution: heapq, bisect and deque."""

import bisect
import heapq
from collections import deque
from collections.abc import Iterable


def k_largest(nums: Iterable[float], k: int) -> list[float]:
    if k <= 0:
        return []
    heap: list[float] = []                 # min-heap of the k largest seen so far
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)     # pop smallest, push x: O(log k)
    out = [heapq.heappop(heap) for _ in range(len(heap))]   # ascending
    out.reverse()
    return out


def merge_sorted(lists: list[list[float]]) -> list[float]:
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out = []
    while heap:
        value, i, pos = heapq.heappop(heap)
        out.append(value)
        if pos + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][pos + 1], i, pos + 1))
    return out


_BREAKPOINTS = [60, 70, 80, 90]
_GRADES = "FDCBA"


def letter_grade(score: float) -> str:
    return _GRADES[bisect.bisect_right(_BREAKPOINTS, score)]


def last_n(items: Iterable, n: int) -> list:
    if n <= 0:
        return []
    return list(deque(items, maxlen=n))
