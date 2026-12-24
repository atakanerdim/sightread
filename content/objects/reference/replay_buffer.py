"""Reference solution: a replay buffer."""

import random


class ReplayBuffer:
    """Fixed-capacity FIFO buffer with uniform sampling without replacement."""

    def __init__(self, capacity: int, seed: int | None = None):
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._data: list = []
        self._next = 0                       # write position once full
        self._rng = random.Random(seed)      # own RNG: reproducible, no global state

    def add(self, item) -> None:
        if len(self._data) < self.capacity:
            self._data.append(item)
        else:
            self._data[self._next] = item    # overwrite the oldest
        self._next = (self._next + 1) % self.capacity

    def sample(self, batch_size: int) -> list:
        if batch_size > len(self._data):
            raise ValueError(f"requested {batch_size}, have {len(self._data)}")
        return self._rng.sample(self._data, batch_size)

    def __len__(self) -> int:
        return len(self._data)


def _self_test() -> None:
    buf = ReplayBuffer(3, seed=0)
    for i in range(2):
        buf.add(i)
    assert len(buf) == 2
    for i in range(2, 5):
        buf.add(i)
    assert len(buf) == 3                                  # capacity never exceeded
    assert sorted(buf.sample(3)) == [2, 3, 4]             # 0 and 1 evicted, all distinct
    assert len(buf.sample(2)) == 2
    try:
        buf.sample(4)
        assert False, "expected ValueError"
    except ValueError:
        pass
    a, b = ReplayBuffer(10, seed=1), ReplayBuffer(10, seed=1)
    for i in range(10):
        a.add(i)
        b.add(i)
    assert a.sample(5) == b.sample(5)                      # reproducible


if __name__ == "__main__":
    _self_test()
    print("ok")
