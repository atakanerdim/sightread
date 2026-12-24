"""Names, objects and copies."""


def make_grid(rows: int, cols: int, fill: int = 0) -> list[list[int]]:
    """Return a rows x cols grid (a list of rows) filled with `fill`.

    Every row must be a separate list: changing grid[0][0] must not change
    any other row.

    make_grid(2, 3) == [[0, 0, 0], [0, 0, 0]]
    make_grid(0, 3) == []
    """
    raise NotImplementedError("Write your code here")


def normalized(values: list[float]) -> list[float]:
    """Return a NEW list in which the values are divided by their sum.

    normalized([1, 1, 2]) == [0.25, 0.25, 0.5]
    The input list must not change.
    Raise ValueError if values is empty or its sum is 0.
    """
    raise NotImplementedError("Write your code here")


def with_tag(record: dict, tag: str) -> dict:
    """Return a NEW record whose "tags" list also contains `tag`.

    - If record has no "tags" key, the new record gets ["<tag>"].
    - If tag is already in the tags, the new record's tags are unchanged.
    - Neither `record` nor its "tags" list may change.

    r = {"id": 7, "tags": ["ml"]}
    with_tag(r, "nlp") == {"id": 7, "tags": ["ml", "nlp"]}
    r == {"id": 7, "tags": ["ml"]}          # still the same
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is [[fill] * cols] * rows wrong, while [fill] * cols is fine for
#    a single row of ints?
# 2. In with_tag, dict(record) is a shallow copy. What exactly is shared
#    between the copy and the original? Why is that enough here if you also
#    copy the tags list, and when would you need copy.deepcopy instead?
# 3. deepcopy is the "safe" choice. What does it cost for a dict that holds
#    a 1 GB array?
