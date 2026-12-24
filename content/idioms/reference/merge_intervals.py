"""Reference solution: merging intervals."""


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    for start, end in intervals:
        if start > end:
            raise ValueError(f"invalid interval ({start}, {end})")
    merged: list[list[int]] = []
    for start, end in sorted(intervals):          # sorted() copies: input untouched
        if merged and start <= merged[-1][1]:      # <= : touching intervals merge
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [(s, e) for s, e in merged]
