"""Sorting and functools."""

from functools import lru_cache, partial, reduce


def rank_students(records: list[dict]) -> list[str]:
    """Return the names ordered by grade (high first), then age (young first),
    then name (A to Z).

    Each record looks like {"name": "Ada", "grade": 90, "age": 21}.
    The input list must not change.
    """
    raise NotImplementedError("Write your code here")


def compose(*funcs):
    """Return a function that applies funcs from RIGHT to LEFT.

    compose(f, g, h)(x) == f(g(h(x)))
    compose()(x) == x            # no functions: identity
    Use functools.reduce.
    """
    raise NotImplementedError("Write your code here")


def min_max_scale(xs: list[float], lo: float = 0.0, hi: float = 1.0) -> list[float]:
    """Linearly map xs so that min(xs) -> lo and max(xs) -> hi.

    min_max_scale([2, 4, 6]) == [0.0, 0.5, 1.0]
    If all values are equal, map every value to lo. Empty input -> [].
    """
    raise NotImplementedError("Write your code here")


# Replace None: a version of min_max_scale that maps to [-1, 1], made with
# functools.partial (not with def or lambda).
to_signed_unit = None


def count_paths(rows: int, cols: int, blocked: frozenset = frozenset()) -> int:
    """Count paths from the top-left cell (0, 0) to the bottom-right cell
    (rows - 1, cols - 1) moving only RIGHT or DOWN, never entering a cell
    in `blocked` (a frozenset of (row, col) tuples).

    count_paths(2, 2) == 2
    count_paths(3, 3, frozenset({(1, 1)})) == 2
    If the start or end cell is blocked, the answer is 0.
    count_paths(14, 14) has 10,400,600 paths; do not walk them one by one: use a memoized recursive helper
    (@lru_cache) defined inside this function.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is `blocked` a frozenset and not a set? What would lru_cache say if
#    a set were passed to the cached function?
# 2. What are the time and memory complexity of count_paths with memoization?
#    Without it?
# 3. In rank_students, can you get the same order with reverse=True and no
#    minus signs? Why not?
