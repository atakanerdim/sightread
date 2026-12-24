"""Hash maps and two pointers."""


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j) with i < j and nums[i] + nums[j] == target, or
    None. If several pairs exist, return the one whose j is smallest (the
    first pair you can complete while scanning left to right) and, for that
    j, the smallest i. O(n).

    two_sum([3, 8, 11, 5], 13) == (1, 3)
    """
    raise NotImplementedError("Write your code here")


def pair_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    """nums is sorted ascending. Return indices (i, j), i < j, with
    nums[i] + nums[j] == target, or None. Use two pointers: O(n) time and
    O(1) extra memory. Any valid pair is accepted.
    """
    raise NotImplementedError("Write your code here")


def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    """Count contiguous subarrays whose sum is exactly k. nums may contain
    negative numbers and zeros, so a sliding window does NOT work.

    Use prefix sums + a dict of how often each prefix sum was seen: O(n).
    count_subarrays_with_sum([1, 1, 1], 2) == 2
    count_subarrays_with_sum([1, -1, 0], 0) == 3
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. two_sum with a dict vs sorting + two pointers: compare time, memory, and
#    what happens to the original indices.
# 2. Why does a sliding window fail for count_subarrays_with_sum when there
#    are negative numbers?
# 3. What is the initial content of your prefix-sum dict, and why?
