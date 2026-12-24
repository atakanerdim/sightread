"""Reference solution: names, objects and copies."""


def make_grid(rows: int, cols: int, fill: int = 0) -> list[list[int]]:
    grid = []
    for _ in range(rows):
        grid.append([fill] * cols)   # a new row object on every iteration
    return grid


def normalized(values: list[float]) -> list[float]:
    total = sum(values)
    if not values or total == 0:
        raise ValueError("values must be non-empty with a non-zero sum")
    result = []
    for v in values:
        result.append(v / total)
    return result


def with_tag(record: dict, tag: str) -> dict:
    new = dict(record)                         # shallow copy of the outer dict
    tags = list(record.get("tags", []))        # copy the inner list too
    if tag not in tags:
        tags.append(tag)
    new["tags"] = tags
    return new
