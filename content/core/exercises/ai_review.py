"""Review code written by an AI assistant."""


def dedupe(items, seen=[]):
    """Return a new list with duplicates removed, keeping the first
    occurrence of every item in its original order.

    dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
    Each call is independent of earlier calls.
    """
    result = []
    for item in items:
        if item not in seen:
            seen.append(item)
            result.append(item)
    return result


def window_sums(values, window):
    """Return the sum of every run of `window` consecutive values.

    window_sums([1, 2, 3, 4], 2) == [3, 5, 7]
    window_sums([1, 2, 3], 3) == [6]
    If window > len(values), return [].
    """
    sums = []
    for i in range(len(values) - window):
        sums.append(sum(values[i:i + window]))
    return sums


def scale_rows(rows, factor):
    """Return a NEW list of rows in which every number is multiplied by factor.

    scale_rows([[1, 2], [3]], 10) == [[10, 20], [30]]
    The input `rows` must not change.
    """
    result = rows.copy()
    for row in result:
        for j in range(len(row)):
            row[j] = row[j] * factor
    return result


# Follow-up questions
# 1. dedupe uses `item not in seen` with a list. Even after the fix, what is
#    its complexity, and how would you make it O(n)?
# 2. window_sums recomputes every sum from scratch: O(n * window). Describe an
#    O(n) version.
# 3. Which of the three bugs would a quick manual test with ONE call have missed?
