"""Top-k frequent words."""


def top_k_frequent(words: list[str], k: int) -> list[str]:
    """Return the k most frequent words, most frequent first.

    Ties are broken alphabetically. Words are case-sensitive.
    top_k_frequent(["b", "a", "b", "c", "a", "d"], 2) == ["a", "b"]
    k <= 0 returns []. A k larger than the number of distinct words
    returns all of them.
    """
    raise NotImplementedError("Write your code here")


def top_k_frequent_heap(words: list[str], k: int) -> list[str]:
    """Same contract as top_k_frequent, without sorting every word: use a heap."""
    raise NotImplementedError("Write your code here")
