"""A replay buffer."""


class ReplayBuffer:
    """A fixed-capacity buffer of items, sampled at random.

    ReplayBuffer(capacity, seed=None); capacity < 1 raises ValueError.
    Items can be anything.
    """

    def __init__(self, capacity: int, seed: int | None = None):
        raise NotImplementedError("Write your code here")

    def add(self, item) -> None:
        """Store an item. When the buffer is full, the OLDEST item is overwritten."""
        raise NotImplementedError("Write your code here")

    def sample(self, batch_size: int) -> list:
        """Return batch_size DISTINCT stored items, chosen uniformly at random
        without replacement. batch_size > len(buffer) raises ValueError.
        Sampling is reproducible from `seed` and does not touch the global
        random state."""
        raise NotImplementedError("Write your code here")

    def __len__(self) -> int:
        """Number of stored items; never more than capacity."""
        raise NotImplementedError("Write your code here")
