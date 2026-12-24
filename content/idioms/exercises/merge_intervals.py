"""Merging intervals."""


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge intervals that overlap or touch.

    Each interval is a (start, end) tuple with start <= end; anything else
    raises ValueError. The result is sorted by start.

    merge_intervals([(1, 3), (2, 6), (8, 10)]) == [(1, 6), (8, 10)]
    merge_intervals([(1, 2), (2, 3)]) == [(1, 3)]      # touching counts
    merge_intervals([(5, 6), (1, 2)]) == [(1, 2), (5, 6)]
    The input list must not change.
    """
    raise NotImplementedError("Write your code here")
