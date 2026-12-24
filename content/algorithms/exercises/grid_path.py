"""Shortest path on a grid."""


def grid_shortest_path(grid: list[list[int]], start: tuple[int, int], goal: tuple[int, int]) -> int:
    """Length of the shortest path from start to goal on a 0/1 grid, moving
    up, down, left or right.

    grid[r][c] == 0 is free, 1 is an obstacle; start and goal are (row, col).
    The answer is the number of moves, so start == goal gives 0.
    If start or goal is an obstacle, or goal cannot be reached, return -1.
    The search must be O(rows * cols).
    """
    raise NotImplementedError("Write your code here")
