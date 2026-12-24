"""A data loader."""

import math
import random


class DataLoader:
    def __init__(self, dataset, batch_size: int, shuffle: bool = False, seed: int | None = None,
                 drop_last: bool = False, collate_fn=None):
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is DataLoader an iterable (with __iter__) and not an iterator (with
#    __next__)? What would break across epochs otherwise?
# 2. Why does each epoch need a different permutation, and why must the
#    whole sequence still be reproducible from the seed?
# 3. With drop_last=False and batch norm in the model, what can a final
#    batch of size 1 cause?
