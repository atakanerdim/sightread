"""Reference solution: shortest path on a grid."""

from collections import deque


def grid_shortest_path(grid: list[list[int]], start: tuple[int, int], goal: tuple[int, int]) -> int:
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return -1
    q = deque([(start, 0)])
    seen = {start}
    while q:
        (r, c), d = q.popleft()
        if (r, c) == goal:
            return d
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc] and (nr, nc) not in seen:
                seen.add((nr, nc))          # mark when pushing, not when popping
                q.append(((nr, nc), d + 1))
    return -1


def _self_test() -> None:
    open_grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert grid_shortest_path(open_grid, (0, 0), (2, 2)) == 4
    assert grid_shortest_path(open_grid, (0, 0), (2, 0)) == 2           # a DFS can wander and return 6
    wall = [[0, 1, 0], [0, 1, 0], [0, 0, 0]]
    assert grid_shortest_path(wall, (0, 0), (0, 2)) == 6           # around the wall
    closed = [[0, 1, 0], [1, 1, 0], [0, 0, 0]]
    assert grid_shortest_path(closed, (0, 0), (2, 2)) == -1         # unreachable
    assert grid_shortest_path(open_grid, (1, 1), (1, 1)) == 0       # start == goal
    assert grid_shortest_path([[1, 0]], (0, 0), (0, 1)) == -1        # blocked start


if __name__ == "__main__":
    _self_test()
    print("ok")
