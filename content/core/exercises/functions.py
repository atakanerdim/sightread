"""Functions and arguments."""


def describe(*values: float, precision: int = 2) -> dict:
    """Summarise any number of values.

    describe(1, 2, 3, 4) == {"count": 4, "min": 1, "max": 4, "mean": 2.5}
    describe(1, 2, 2, precision=1) == {"count": 3, "min": 1, "max": 2, "mean": 1.7}

    - "mean" is rounded with round(mean, precision); min and max are not.
    - precision can only be given by keyword (it already is, because it
      comes after *values - think about why).
    - Raise ValueError if no values are given.
    """
    raise NotImplementedError("Write your code here")


def merge_configs(*configs: dict, **overrides) -> dict:
    """Merge dicts left to right into a NEW dict; later ones win.
    Keyword arguments are applied last and win over everything.

    merge_configs({"lr": 0.1, "epochs": 5}, {"lr": 0.01}, epochs=10)
        == {"lr": 0.01, "epochs": 10}
    merge_configs() == {}
    None of the input dicts may change.
    """
    raise NotImplementedError("Write your code here")


def append_to(item, target: list | None = None) -> list:
    """Append item to target and return target.

    If target is not given, start from a NEW empty list on every call.
    append_to(1) == [1]
    append_to(2) == [2]        # not [1, 2]!
    xs = [0]; append_to(5, xs) is xs and xs == [0, 5]
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. When exactly is a default value like `acc=[]` evaluated? Why does
#    `target=None` + a check inside the function fix the problem?
# 2. In describe, what would happen to precision if it were placed BEFORE
#    *values: def describe(precision=2, *values)? Try describe(1, 2, 3).
# 3. merge_configs uses "last one wins". Name a real ML situation where this
#    order matters (hint: default config, experiment config, command line).
