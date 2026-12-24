"""Graphs: islands and topological order."""

import heapq
from collections import deque


def count_islands(grid: list[list[int]]) -> int:
    """Count groups of 1-cells connected up/down/left/right (not diagonally).

    count_islands([[1, 1, 0],
                   [0, 1, 0],
                   [1, 0, 1]]) == 3
    The input grid must NOT be modified. An empty grid has 0 islands.
    Use an explicit stack or queue (recursion can hit Python's depth limit
    on a 1000 x 1000 island).
    """
    raise NotImplementedError("Write your code here")


def topological_order(deps: dict[str, list[str]]) -> list[str]:
    """deps[task] = the tasks that must come BEFORE `task`.

    Return all tasks (every name that appears as a key or inside a list) in
    an order that respects every dependency. When several tasks are ready
    at the same time, take the alphabetically smallest first, so the answer
    is unique. If the dependencies contain a cycle, raise ValueError.

    topological_order({"train": ["load", "tokenize"], "tokenize": ["load"],
                       "eval": ["train"]})
        == ["load", "tokenize", "train", "eval"]
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Complexity of count_islands for an r x c grid, time and memory?
# 2. Autograd computes gradients in reverse topological order of the
#    computation graph. Why must a node's gradient be complete before it is
#    passed on to its inputs?
# 3. How did you detect the cycle in Kahn's algorithm?
