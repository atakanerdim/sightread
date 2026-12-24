"""Dynamic programming."""


def coin_change(coins: list[int], amount: int) -> int:
    """Fewest coins (unlimited supply of each value) that add up to amount,
    or -1 if impossible. amount 0 needs 0 coins.

    coin_change([1, 5, 6, 9], 11) == 2       # 5 + 6; greedy would give 3
    """
    raise NotImplementedError("Write your code here")


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance: the minimum number of single-character
    insertions, deletions and substitutions that turn a into b.

    edit_distance("kitten", "sitting") == 3
    This is the core of the word error rate (WER) in speech recognition.
    """
    raise NotImplementedError("Write your code here")


def lis_length(nums: list[int]) -> int:
    """Length of the longest STRICTLY increasing subsequence (not necessarily
    contiguous).

    lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4     # e.g. 2, 3, 7, 18
    O(n^2) DP is fine; O(n log n) with bisect is a bonus.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Memory of edit_distance with a full table, and how to reduce it to
#    O(min(len(a), len(b))).
# 2. Why does greedy fail for coin_change([1, 5, 6, 9], 11)?
# 3. Compute the word error rate of a hypothesis vs a reference sentence with
#    your edit_distance: what would you change to work on words instead of
#    characters?
