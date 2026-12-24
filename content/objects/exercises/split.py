"""Train, validation and test split.

Specification
-------------
train_val_test_split(items, ratios=(0.8, 0.1, 0.1), seed=0) -> (train, val, test)

Shuffle a copy of items and split it into three lists.

- ratios: three non-negative numbers that sum to 1 (within 1e-9);
  anything else raises ValueError.
- n_train = int(n * ratios[0]), n_val = int(n * ratios[1]); test gets
  the rest, so no item is lost.
- The three parts are disjoint and together contain every item once.
- The shuffle uses random.Random(seed): the same seed gives the same
  split, and the global random state is not touched.
- The input list is not modified.
"""

import random


def train_val_test_split(items: list, ratios: tuple[float, float, float] = (0.8, 0.1, 0.1),
                         seed: int = 0) -> tuple[list, list, list]:
    raise NotImplementedError("Write your code here")
