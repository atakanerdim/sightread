"""Reference solution: itertools."""

import itertools


def param_grid(grid: dict[str, list]) -> list[dict]:
    keys = list(grid)
    return [dict(zip(keys, values)) for values in itertools.product(*grid.values())]


def run_length_encode(text: str) -> list[tuple[str, int]]:
    return [(ch, len(list(group))) for ch, group in itertools.groupby(text)]


def run_length_decode(pairs: list[tuple[str, int]]) -> str:
    return "".join(ch * n for ch, n in pairs)


def pairwise_deltas(xs: list[float]) -> list[float]:
    return [b - a for a, b in itertools.pairwise(xs)]


def best_so_far(losses: list[float]) -> list[float]:
    return list(itertools.accumulate(losses, min))
