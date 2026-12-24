"""Reference solution: sliding window maximum."""

from collections import deque


def sliding_window_max(nums: list[int], k: int) -> list[int]:
    if not 1 <= k <= len(nums):
        raise ValueError(f"need 1 <= k <= {len(nums)}, got {k}")
    dq: deque[int] = deque()            # indices; nums[dq] is decreasing
    out = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:  # smaller ones can never be the max again
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:               # front fell out of the window
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


def _self_test() -> None:
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_window_max([4, 2, 7], 1) == [4, 2, 7]
    assert sliding_window_max([4, 2, 7], 3) == [7]
    assert sliding_window_max([5, 4, 3, 2, 1], 2) == [5, 4, 3, 2]   # front must expire
    assert sliding_window_max([2, 2, 2], 2) == [2, 2]
    try:
        sliding_window_max([1], 2)
        assert False, "expected ValueError"
    except ValueError:
        pass


if __name__ == "__main__":
    _self_test()
    print("ok")
