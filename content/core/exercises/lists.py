"""Lists and slicing."""


def rotate(items: list, k: int) -> list:
    """Return a new list rotated to the RIGHT by k positions.

    rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    rotate([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]   # negative k: to the left
    rotate([1, 2, 3], 7) == [3, 1, 2]                # k larger than len wraps
    rotate([], 3) == []
    """
    raise NotImplementedError("Write your code here")


def chunk(items: list, size: int) -> list[list]:
    """Split items into consecutive pieces of length `size`.

    The last piece may be shorter.
    chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    chunk([], 3) == []
    Raise ValueError if size <= 0.
    """
    raise NotImplementedError("Write your code here")


def second_largest(nums: list[float]) -> float:
    """Return the second largest DISTINCT value.

    second_largest([3, 1, 3, 2]) == 2
    second_largest([5, 5, 4]) == 4
    Raise ValueError if there are fewer than two distinct values.
    Try to do it in a single pass, without sorting.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. What are the time and memory costs of your rotate? Is slicing O(1)?
# 2. second_largest: compare the single-pass solution with
#    sorted(set(nums))[-2]. Give the complexity of both. Which one would you
#    write first in an interview, and why?
# 3. How would chunk change if items were a huge stream that does not fit
#    in memory? (Generators are the tool.)
