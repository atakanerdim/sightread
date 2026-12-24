"""Reference solution: sorting and functools."""

from functools import lru_cache, partial, reduce


def rank_students(records: list[dict]) -> list[str]:
    ordered = sorted(records, key=lambda r: (-r["grade"], r["age"], r["name"]))
    return [r["name"] for r in ordered]


def compose(*funcs):
    return reduce(lambda f, g: lambda x: f(g(x)), funcs, lambda x: x)


def min_max_scale(xs: list[float], lo: float = 0.0, hi: float = 1.0) -> list[float]:
    if not xs:
        return []
    low, high = min(xs), max(xs)
    if high == low:
        return [lo for _ in xs]
    return [lo + (x - low) * (hi - lo) / (high - low) for x in xs]


to_signed_unit = partial(min_max_scale, lo=-1.0, hi=1.0)


def count_paths(rows: int, cols: int, blocked: frozenset = frozenset()) -> int:
    @lru_cache(maxsize=None)
    def paths_from(r: int, c: int) -> int:
        if r >= rows or c >= cols or (r, c) in blocked:
            return 0
        if (r, c) == (rows - 1, cols - 1):
            return 1
        return paths_from(r + 1, c) + paths_from(r, c + 1)

    return paths_from(0, 0)
