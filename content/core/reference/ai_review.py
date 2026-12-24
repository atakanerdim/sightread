"""Reference solution: review code written by an ai assistant."""


def dedupe(items):
    # Bug 1: mutable default argument. The list was created once, at def time,
    # and shared by every call. Fix: no shared state at all; a local set also
    # makes membership checks O(1), so the whole function is O(n).
    seen_set = set()
    result = []
    for item in items:
        if item not in seen_set:
            seen_set.add(item)
            result.append(item)
    return result


def window_sums(values, window):
    # Bug 2: off-by-one. There are len(values) - window + 1 windows.
    if window > len(values):
        return []
    sums = []
    for i in range(len(values) - window + 1):
        sums.append(sum(values[i:i + window]))
    return sums


def scale_rows(rows, factor):
    # Bug 3: rows.copy() is a shallow copy; the inner lists were shared, so
    # the input was modified. Fix: build new inner lists.
    result = []
    for row in rows:
        new_row = []
        for x in row:
            new_row.append(x * factor)
        result.append(new_row)
    return result
