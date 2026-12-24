"""heapq, bisect and deque."""

import bisect
import heapq
from collections import deque
from collections.abc import Iterable


def k_largest(nums: Iterable[float], k: int) -> list[float]:
    """Return the k largest values in DESCENDING order.

    Keep a min-heap of size at most k while you scan the input once:
    O(n log k) time, O(k) memory. The input may be a generator.
    k_largest([5, 1, 9, 3, 7], 3) == [9, 7, 5]
    If k <= 0 return []; if k > n return all values, descending.
    """
    raise NotImplementedError("Write your code here")


def merge_sorted(lists: list[list[float]]) -> list[float]:
    """Merge already-sorted lists into one sorted list in O(N log k)
    (N = total items, k = number of lists).

    merge_sorted([[1, 4, 9], [2, 3], [], [0, 10]]) == [0, 1, 2, 3, 4, 9, 10]
    Hint: heap entries (value, list_index, position).
    """
    raise NotImplementedError("Write your code here")


def letter_grade(score: float) -> str:
    """Map a score to a grade with bisect:
    below 60 -> "F", [60, 70) -> "D", [70, 80) -> "C", [80, 90) -> "B", 90+ -> "A".
    """
    raise NotImplementedError("Write your code here")


def last_n(items: Iterable, n: int) -> list:
    """Return the last n items of an iterable (which may be a huge generator)
    using O(n) memory. last_n(range(10), 3) == [7, 8, 9]; n <= 0 gives [].
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. k_largest: compare O(n log k) with sorting, O(n log n). For n = 10**8 and
#    k = 10, roughly how many times fewer comparisons is that?
# 2. merge_sorted: why do the heap entries need the list index in the middle?
#    What happens with (value, list) entries when two values are equal?
# 3. Where would you use merge_sorted in an ML pipeline? (Hint: sorted shards
#    on disk that do not fit in memory.)
