"""Reference solution: a data loader."""

import math
import random


class DataLoader:
    def __init__(self, dataset, batch_size: int, shuffle: bool = False, seed: int | None = None,
                 drop_last: bool = False, collate_fn=None):
        if batch_size < 1:
            raise ValueError("batch_size must be >= 1")
        self.dataset = dataset
        self.batch_size = batch_size
        self.shuffle = shuffle
        self.drop_last = drop_last
        self.collate_fn = collate_fn
        self._rng = random.Random(seed)

    def __len__(self) -> int:
        n = len(self.dataset)
        return n // self.batch_size if self.drop_last else math.ceil(n / self.batch_size)

    def __iter__(self):
        indices = list(range(len(self.dataset)))
        if self.shuffle:
            self._rng.shuffle(indices)          # new permutation every epoch
        for start in range(0, len(indices), self.batch_size):
            idx = indices[start:start + self.batch_size]
            if self.drop_last and len(idx) < self.batch_size:
                return
            batch = [self.dataset[i] for i in idx]
            yield self.collate_fn(batch) if self.collate_fn else batch
