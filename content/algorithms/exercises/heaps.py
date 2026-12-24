"""Heaps."""

import heapq


def k_closest(points: list[tuple[float, float]], k: int) -> list[tuple[float, float]]:
    """Return the k points closest to the origin (0, 0), closest first.
    Ties in distance: keep the order in which the points appear in the input.
    Use a heap: O(n log k). k <= 0 -> []; k > n -> all points.

    k_closest([(1, 3), (-2, 2), (5, 8), (0, 1)], 2) == [(0, 1), (-2, 2)]
    """
    raise NotImplementedError("Write your code here")


def min_rooms(meetings: list[tuple[int, int]]) -> int:
    """Minimum number of rooms so that no two meetings in the same room
    overlap. A meeting is (start, end) with start < end; a meeting that ends
    at t and one that starts at t can use the same room.

    min_rooms([(0, 30), (5, 10), (15, 20)]) == 2
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why do you not need math.sqrt to compare distances?
# 2. How did you keep the input order for ties? What would go wrong with
#    (distance, point) heap entries if points were not comparable objects?
# 3. Name an ML use of "keep the best k so far": (hint: beam search, top-k
#    sampling, nearest neighbours).
