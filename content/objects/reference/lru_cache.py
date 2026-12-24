"""Reference solution: an LRU cache."""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._d: OrderedDict = OrderedDict()

    def get(self, key):
        if key not in self._d:
            return -1
        self._d.move_to_end(key)            # mark as most recently used
        return self._d[key]

    def put(self, key, value) -> None:
        if key in self._d:
            self._d.move_to_end(key)
        self._d[key] = value
        if len(self._d) > self.capacity:
            self._d.popitem(last=False)      # evict least recently used


def _self_test() -> None:
    c = LRUCache(2)
    assert c.get(1) == -1                    # miss
    c.put(1, 10)
    c.put(2, 20)
    assert c.get(1) == 10                    # refreshes 1
    c.put(3, 30)                             # evicts 2 (least recently used)
    assert c.get(2) == -1
    assert c.get(3) == 30
    c.put(1, 11)                             # update + refresh 1
    c.put(4, 40)                             # evicts 3
    assert c.get(1) == 11
    assert c.get(3) == -1


if __name__ == "__main__":
    _self_test()
    print("ok")
