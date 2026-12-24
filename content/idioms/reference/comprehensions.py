"""Reference solution: comprehensions."""


def squares_of_evens(nums: list[int]) -> list[int]:
    return [x * x for x in nums if x % 2 == 0]


def relu(xs: list[float]) -> list[float]:
    return [x if x > 0 else 0 for x in xs]


def word_lengths(words: list[str]) -> dict[str, int]:
    return {w: len(w) for w in words}


def flatten(matrix: list[list]) -> list:
    return [x for row in matrix for x in row]


def transpose(matrix: list[list]) -> list[list]:
    return [list(col) for col in zip(*matrix, strict=True)]
