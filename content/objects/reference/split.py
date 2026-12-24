"""Reference solution: train, validation and test split."""

import random


def train_val_test_split(items: list, ratios: tuple[float, float, float] = (0.8, 0.1, 0.1),
                         seed: int = 0) -> tuple[list, list, list]:
    """Shuffle a copy of items and split it into (train, val, test).

    - ratios: three non-negative numbers that sum to 1 (within 1e-9);
      otherwise ValueError.
    - n_train = int(n * ratios[0]), n_val = int(n * ratios[1]),
      test gets the rest, so no item is lost.
    - The three parts are disjoint and together contain every item once.
    - The shuffle uses random.Random(seed): the same seed gives the same
      split; the global random state is not touched.
    - The input list is not modified.
    """
    if len(ratios) != 3 or any(r < 0 for r in ratios) or abs(sum(ratios) - 1) > 1e-9:
        raise ValueError(f"ratios must be 3 non-negative numbers summing to 1, got {ratios}")
    shuffled = list(items)
    random.Random(seed).shuffle(shuffled)
    n = len(shuffled)
    n_train = int(n * ratios[0])
    n_val = int(n * ratios[1])
    train = shuffled[:n_train]
    val = shuffled[n_train:n_train + n_val]
    test = shuffled[n_train + n_val:]
    return train, val, test


# Follow-up questions
# 1. Which of your tests would catch a version that splits WITHOUT shuffling?
#    Is that a bug for every dataset? (Hint: time series.)
# 2. Your items might contain duplicates (the same sentence twice). How does
#    that affect a "parts are disjoint" test, and how did you write it?
# 3. What is a fixture better at than a module-level constant list?
