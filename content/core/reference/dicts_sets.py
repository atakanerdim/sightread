"""Reference solution: dictionaries and sets."""

import string


def word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for raw in text.split():
        word = raw.lower().strip(string.punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def invert(mapping: dict) -> dict:
    result: dict = {}
    for key, value in mapping.items():
        result.setdefault(value, []).append(key)
    for value in result:
        result[value] = sorted(result[value])
    return result


def first_repeated(items: list):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None
