"""Reference solution: functions and arguments."""


def describe(*values: float, precision: int = 2) -> dict:
    if not values:
        raise ValueError("describe() needs at least one value")
    mean = sum(values) / len(values)
    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": round(mean, precision),
    }


def merge_configs(*configs: dict, **overrides) -> dict:
    merged: dict = {}
    for config in configs:
        merged.update(config)
    merged.update(overrides)
    return merged


def append_to(item, target: list | None = None) -> list:
    if target is None:
        target = []
    target.append(item)
    return target
