"""Dictionaries and sets."""

import string


def word_counts(text: str) -> dict[str, int]:
    """Count words, case-insensitively.

    - Split on whitespace.
    - Lowercase every word and strip punctuation characters
      (string.punctuation) from both ends of it.
    - Skip words that become empty.

    word_counts("The cat, the hat.") == {"the": 2, "cat": 1, "hat": 1}
    """
    raise NotImplementedError("Write your code here")


def invert(mapping: dict) -> dict:
    """Swap keys and values. Keys that share a value are collected in a
    sorted list.

    invert({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}
    invert({}) == {}
    If a value cannot be a dict key (for example a list), the TypeError that
    Python raises is fine - do not hide it.
    """
    raise NotImplementedError("Write your code here")


def first_repeated(items: list):
    """Return the first item whose SECOND occurrence comes earliest.

    first_repeated(["a", "b", "c", "b", "a"]) == "b"
    first_repeated([1, 2, 3]) is None
    Must run in O(n) time.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why can a tuple be a dict key but a list cannot? What does "hashable"
#    mean, and what would go wrong if you could mutate a key?
# 2. What is the average cost of `x in some_list` vs `x in some_set`? What
#    would first_repeated cost with a list instead of a set?
# 3. Since Python 3.7, what does a dict guarantee about iteration order?
