"""Reference solution: heaps."""

import heapq


def k_closest(points: list[tuple[float, float]], k: int) -> list[tuple[float, float]]:
    if k <= 0:
        return []
    heap: list[tuple[float, int, tuple[float, float]]] = []   # max-heap via negation
    for i, (x, y) in enumerate(points):
        entry = (-(x * x + y * y), -i, (x, y))   # -i: among equal distances, the LATER point is "worse"
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif entry > heap[0]:
            heapq.heapreplace(heap, entry)
    best = sorted(heap, reverse=True)            # closest first, earlier index first
    return [p for _, _, p in best]


def min_rooms(meetings: list[tuple[int, int]]) -> int:
    ends: list[int] = []
    for start, end in sorted(meetings):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)
