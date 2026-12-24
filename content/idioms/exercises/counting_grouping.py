"""Counting and grouping."""

from collections import Counter, defaultdict, namedtuple


def anagram_groups(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other (same letters, any order).

    - Inside a group, words are sorted alphabetically.
    - Groups are sorted by their first word.
    anagram_groups(["tea", "eat", "bat", "ate", "tab", "cat"])
        == [["ate", "eat", "tea"], ["bat", "tab"], ["cat"]]
    """
    raise NotImplementedError("Write your code here")


def build_vocab(texts: list[str], min_count: int = 1) -> dict[str, int]:
    """Build a word -> index vocabulary, like the first step of a tokenizer.

    - Words are whitespace-separated and lowercased (no punctuation handling).
    - Index 0 is reserved for "<unk>" (unknown word) and is always present.
    - Words that appear fewer than min_count times in total are left out.
    - The other words get indices 1, 2, 3, ... in order of DESCENDING count;
      equal counts are ordered alphabetically.

    build_vocab(["the cat", "The dog the end"], min_count=1)
        == {"<unk>": 0, "the": 1, "cat": 2, "dog": 3, "end": 4}
    """
    raise NotImplementedError("Write your code here")


# Define a namedtuple called EpisodeResult with the fields env, ret, length
# (in this order). Replace the None below.
EpisodeResult = None


def mean_return_by_env(results: list) -> dict[str, float]:
    """Return {env: mean of ret} over a list of EpisodeResult.

    Environments appear in the order they are first seen.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. anagram_groups: what is the cost of sorted(word) as a key for a word of
#    length L? Suggest a key that is O(L) instead (hint: letter counts).
# 2. Why does a real tokenizer reserve indices for special tokens like
#    <unk> and <pad>? What would happen at test time without <unk>?
# 3. defaultdict(list) vs dict.setdefault: is there any difference in what
#    happens when you only READ a missing key?
