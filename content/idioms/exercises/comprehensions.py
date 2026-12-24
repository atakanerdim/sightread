"""Comprehensions."""


def squares_of_evens(nums: list[int]) -> list[int]:
    """squares_of_evens([1, 2, 3, 4]) == [4, 16]"""
    raise NotImplementedError("Write your code here")


def relu(xs: list[float]) -> list[float]:
    """Replace negative values with 0, keep the others: relu([-2, 3, -1]) == [0, 3, 0]"""
    raise NotImplementedError("Write your code here")


def word_lengths(words: list[str]) -> dict[str, int]:
    """word_lengths(["ml", "python"]) == {"ml": 2, "python": 6}"""
    raise NotImplementedError("Write your code here")


def flatten(matrix: list[list]) -> list:
    """flatten([[1, 2], [3], []]) == [1, 2, 3]"""
    raise NotImplementedError("Write your code here")


def transpose(matrix: list[list]) -> list[list]:
    """transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

    transpose([]) == []
    All rows must have the same length; raise ValueError otherwise.
    (Hint: zip(*matrix, strict=True).)
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Rewrite flatten as two nested for loops. Which loop comes first in the
#    comprehension, and why?
# 2. When would you NOT use a comprehension, even though you could?
# 3. sum([x * x for x in xs]) vs sum(x * x for x in xs): what is the memory
#    difference for 10**8 elements?
