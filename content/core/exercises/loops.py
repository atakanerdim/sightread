"""Loops."""


def running_max(nums: list[float]) -> list[float]:
    """Return a list whose i-th element is max(nums[:i + 1]).

    running_max([3, 1, 4, 1, 5]) == [3, 3, 4, 4, 5]
    running_max([]) == []
    Do it in one pass (O(n)), not by calling max on every prefix.
    """
    raise NotImplementedError("Write your code here")


def pair_up(names: list[str], scores: list[int]) -> list[str]:
    """Return ["<name>: <score>", ...] by pairing the two lists in order.

    pair_up(["Ada", "Can"], [90, 75]) == ["Ada: 90", "Can: 75"]
    Raise ValueError if the lists have different lengths (plain zip would
    silently drop the extra items - that is exactly the bug to avoid).
    """
    raise NotImplementedError("Write your code here")


def first_index_above(nums: list[float], threshold: float) -> int:
    """Return the index of the first element strictly greater than threshold,
    or -1 if there is none. Stop as soon as you find it.

    first_index_above([1, 5, 2, 8], 4) == 1
    first_index_above([1, 2], 10) == -1
    """
    raise NotImplementedError("Write your code here")


def collatz_steps(n: int) -> int:
    """Count the steps needed to reach 1 with the Collatz rule:
    if n is even, n = n // 2; otherwise n = 3 * n + 1.

    collatz_steps(1) == 0
    collatz_steps(6) == 8      # 6 3 10 5 16 8 4 2 1
    Raise ValueError if n < 1.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is `for i, x in enumerate(nums)` preferred over
#    `for i in range(len(nums))`? Name one situation where you still need an index.
# 2. Nobody has proven that the Collatz loop always ends. If this were
#    production code, what would you add to the while loop?
# 3. running_max: what is the complexity of the "max of every prefix" version?
