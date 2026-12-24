"""Context managers."""

import os
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def temporary_attr(obj, name: str, value):
    """Set obj.<name> = value inside the with-block; restore it afterwards,
    also when the block raises.

    If obj had no such attribute before, remove it afterwards.
    This is the pattern behind "switch the model to eval mode, then switch back".

        with temporary_attr(model, "training", False):
            ...                     # model.training is False here
        # model.training is back to its old value here
    """
    raise NotImplementedError("Write your code here")
    yield  # (keeps this a generator until you write it; remove when done)


@contextmanager
def atomic_write(path: Path, encoding: str = "utf-8"):
    """Write a text file all-or-nothing.

        with atomic_write(Path("ckpt.json")) as f:
            f.write(...)

    - Yield a file object opened for writing on a TEMPORARY file in the same
      folder as `path` (for example path.name + ".tmp").
    - If the block finishes normally: close the temp file and move it over
      `path` with os.replace (this replaces an existing file in one step).
    - If the block raises (anything, including KeyboardInterrupt - think about
      which except clause catches that): close and delete the temp file, leave `path`
      exactly as it was (or absent), and let the exception propagate.
    - No temporary file may be left behind in either case.
    """
    raise NotImplementedError("Write your code here")
    yield  # (keeps this a generator until you write it; remove when done)


# Follow-up questions
# 1. A training job is killed while saving a checkpoint with a plain
#    open(path, "w"). What can the next run find on disk? How does
#    atomic_write prevent it?
# 2. Why must the temporary file be in the SAME folder as the target?
#    (Hint: what does a "rename" across two different disks become?)
# 3. torch.no_grad() is a context manager. What does it set on entry, and what
#    does it restore on exit?
