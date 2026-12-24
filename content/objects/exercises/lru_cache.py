"""An LRU cache."""


class LRUCache:
    """A cache that holds at most `capacity` keys and evicts the least recently used.

    LRUCache(capacity); capacity < 1 raises ValueError.
    get and put are O(1) on average.
    """

    def __init__(self, capacity: int):
        raise NotImplementedError("Write your code here")

    def get(self, key):
        """Return the value, or -1 if the key is missing. A successful get
        makes the key the most recently used."""
        raise NotImplementedError("Write your code here")

    def put(self, key, value) -> None:
        """Insert or update; the key becomes the most recently used. If the
        cache then holds more than `capacity` keys, remove the least
        recently used one."""
        raise NotImplementedError("Write your code here")
