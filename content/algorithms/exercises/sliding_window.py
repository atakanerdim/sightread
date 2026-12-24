"""Sliding windows."""


def max_window_sum(nums: list[int], k: int) -> int:
    """Largest sum of k consecutive elements. Raise ValueError if
    k < 1 or k > len(nums). Do not re-sum each window (that is O(n*k)).

    max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    """
    raise NotImplementedError("Write your code here")


def longest_unique_substring(s: str) -> int:
    """Length of the longest substring without repeated characters.

    longest_unique_substring("abcabcbb") == 3      # "abc"
    longest_unique_substring("pwwkew") == 3        # "wke"
    longest_unique_substring("") == 0
    """
    raise NotImplementedError("Write your code here")


def shortest_window_at_least(nums: list[int], target: int) -> int:
    """nums contains POSITIVE integers. Return the length of the shortest
    contiguous subarray whose sum is >= target, or 0 if there is none.

    shortest_window_at_least([2, 3, 1, 2, 4, 3], 7) == 2    # [4, 3]
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. In shortest_window_at_least, why do the numbers have to be positive for
#    the "shrink from the left" step to be correct?
# 2. longest_unique_substring: what is your extra memory, in terms of the
#    alphabet size?
# 3. Where do sliding windows show up in ML code? (Hint: moving averages,
#    convolutions, context windows of language models.)
