"""Reference solution: top-k frequent words."""

import heapq
from collections import Counter


def top_k_frequent(words: list[str], k: int) -> list[str]:
    if k <= 0:
        return []
    counts = Counter(words)                                   # O(n)
    ranked = sorted(counts, key=lambda w: (-counts[w], w))    # O(u log u)
    return ranked[:k]


def top_k_frequent_heap(words: list[str], k: int) -> list[str]:   # O(n + u log k)
    if k <= 0:
        return []
    counts = Counter(words)
    return [w for _, w in heapq.nsmallest(k, ((-c, w) for w, c in counts.items()))]


def _self_test() -> None:
    assert top_k_frequent(["b", "a", "b", "c", "a", "d"], 2) == ["a", "b"]   # example, tie a/b
    assert top_k_frequent([], 3) == []                                       # empty
    assert top_k_frequent(["x", "y", "x"], 10) == ["x", "y"]                 # k > distinct
    assert top_k_frequent(["c", "b", "a"], 2) == ["a", "b"]                  # all tied -> alphabetical
    assert top_k_frequent(["a"], 0) == []                                    # k = 0
    assert top_k_frequent(["B", "a", "B"], 1) == ["B"]                       # case-sensitive


if __name__ == "__main__":
    _self_test()
    print("ok")
