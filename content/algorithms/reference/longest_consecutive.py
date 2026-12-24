"""Reference solution: longest consecutive run."""


def longest_consecutive(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:              # x starts a run: each run is walked once -> O(n)
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best
