"""Reference solution: context managers."""

import os
from contextlib import contextmanager
from pathlib import Path

_MISSING = object()   # sentinel: "there was no attribute" (None could be a real value)


@contextmanager
def temporary_attr(obj, name: str, value):
    old = getattr(obj, name, _MISSING)
    setattr(obj, name, value)
    try:
        yield obj
    finally:
        if old is _MISSING:
            delattr(obj, name)
        else:
            setattr(obj, name, old)


@contextmanager
def atomic_write(path: Path, encoding: str = "utf-8"):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    f = open(tmp, "w", encoding=encoding)
    try:
        yield f
    except BaseException:
        f.close()
        tmp.unlink(missing_ok=True)
        raise
    else:
        f.close()
        os.replace(tmp, path)
