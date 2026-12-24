"""Binary search."""


def lower_bound(nums: list[int], target: int) -> int:
    """nums is sorted ascending. Return the first index i with
    nums[i] >= target, or len(nums) if there is none. O(log n).

    lower_bound([1, 3, 3, 5], 3) == 1;  lower_bound([1, 3], 9) == 2
    """
    raise NotImplementedError("Write your code here")


def int_sqrt(n: int) -> int:
    """The largest integer r with r * r <= n, for any n >= 0 (also 10**30).
    Raise ValueError for negative n. Use integers only: float sqrt loses
    precision for large n.
    """
    raise NotImplementedError("Write your code here")


def min_ship_capacity(weights: list[int], days: int) -> int:
    """Packages must be shipped IN ORDER. Each day the ship carries a prefix
    of the remaining packages whose total weight is <= capacity. Return the
    smallest capacity that ships everything within `days` days.

    min_ship_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    Hint: "can we ship with capacity c?" is False and then True as c grows,
    so binary search over c in [max(weights), sum(weights)].
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Complexity of min_ship_capacity in terms of n and S = sum(weights)?
# 2. Why is the search range [max(weights), sum(weights)]?
# 3. Name an ML use of "binary search on the answer". (Hint: the largest
#    batch size that fits in GPU memory, or a temperature that hits a
#    target entropy.)
