"""itertools."""

import itertools


def param_grid(grid: dict[str, list]) -> list[dict]:
    """Expand a hyperparameter grid into every combination (grid search).

    param_grid({"lr": [0.1, 0.01], "batch": [32, 64]}) == [
        {"lr": 0.1, "batch": 32}, {"lr": 0.1, "batch": 64},
        {"lr": 0.01, "batch": 32}, {"lr": 0.01, "batch": 64},
    ]
    The first key changes slowest (like nested loops in key order).
    param_grid({}) == [{}]     # one combination: the empty one
    """
    raise NotImplementedError("Write your code here")


def run_length_encode(text: str) -> list[tuple[str, int]]:
    """run_length_encode("aaabccaa") == [("a", 3), ("b", 1), ("c", 2), ("a", 2)]"""
    raise NotImplementedError("Write your code here")


def run_length_decode(pairs: list[tuple[str, int]]) -> str:
    """The inverse: run_length_decode([("a", 3), ("b", 1)]) == "aaab" """
    raise NotImplementedError("Write your code here")


def pairwise_deltas(xs: list[float]) -> list[float]:
    """Differences of consecutive values: pairwise_deltas([1, 4, 9, 16]) == [3, 5, 7].
    Fewer than two values -> [].
    """
    raise NotImplementedError("Write your code here")


def best_so_far(losses: list[float]) -> list[float]:
    """Running minimum, as in "best validation loss so far" curves:
    best_so_far([0.9, 0.7, 0.8, 0.5]) == [0.9, 0.7, 0.7, 0.5]
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. A grid has 5 hyperparameters with 4 values each. How many runs is that?
#    What alternative to grid search would you suggest, and why?
# 2. Why must the input be sorted before itertools.groupby when you want
#    "one group per key" over the whole input?
# 3. What is the memory use of best_so_far if you return a generator
#    (itertools.accumulate itself) instead of a list?
