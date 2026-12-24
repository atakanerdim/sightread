"""Special methods."""


class SimpleDataset:
    """Pairs of (x, y).

    - SimpleDataset(xs, ys): store COPIES as lists; raise ValueError if the
      lengths differ.
    - len(ds) -> number of pairs.
    - ds[i] -> (xs[i], ys[i]); negative i works; out of range raises IndexError.
    - ds[a:b] -> a NEW SimpleDataset with that slice.
    - iter(ds) -> yields (x, y) pairs.
    - ds1 == ds2 -> True if both hold the same pairs in the same order;
      comparing with a non-SimpleDataset returns NotImplemented.
    - ds1 + ds2 -> a NEW SimpleDataset with ds1's pairs then ds2's
      (like torch's ConcatDataset).
    - repr(ds) -> "SimpleDataset(n=3)"
    """

    def __init__(self, xs, ys):
        raise NotImplementedError("Write your code here")


class Pipeline:
    """A chain of callables applied in order, like nn.Sequential.

    - Pipeline(f, g, h)(x) == h(g(f(x)))     # f is applied FIRST
    - Pipeline()(x) == x
    - len(p) -> number of steps
    - p[i] -> the i-th step; p[a:b] -> a NEW Pipeline with those steps
    - repr(p) -> "Pipeline(3 steps)"   ("Pipeline(1 step)" for one)
    """

    def __init__(self, *steps):
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Your SimpleDataset is iterable. Which method makes `for` work, and what
#    would happen if you deleted __iter__ but kept __getitem__?
# 2. Why should __eq__ return NotImplemented (not False) for other types?
# 3. torch's Dataset only asks for __len__ and __getitem__. Which component
#    then does the shuffling and batching?
