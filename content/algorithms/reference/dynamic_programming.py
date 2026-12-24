"""Reference solution: dynamic programming."""

import bisect


def coin_change(coins: list[int], amount: int) -> int:
    # state: dp[a] = fewest coins for amount a; base: dp[0] = 0; answer: dp[amount]
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return -1 if dp[amount] == INF else int(dp[amount])


def edit_distance(a: str, b: str) -> int:
    # state: row[j] = distance between a[:i] and b[:j]; two rows -> O(len(b)) memory
    prev = list(range(len(b) + 1))           # i = 0: j insertions
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)             # j = 0: i deletions
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            cur[j] = min(prev[j] + 1,        # delete a[i-1]
                         cur[j - 1] + 1,     # insert b[j-1]
                         prev[j - 1] + cost) # substitute (or match)
        prev = cur
    return prev[-1]


def lis_length(nums: list[int]) -> int:
    # tails[k] = smallest possible tail of an increasing subsequence of length k + 1
    tails: list[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)     # bisect_left: strictly increasing
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
