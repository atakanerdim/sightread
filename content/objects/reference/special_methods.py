"""Reference solution: special methods."""


class SimpleDataset:
    def __init__(self, xs, ys):
        self.xs, self.ys = list(xs), list(ys)
        if len(self.xs) != len(self.ys):
            raise ValueError(f"len(xs)={len(self.xs)} != len(ys)={len(self.ys)}")

    def __len__(self) -> int:
        return len(self.xs)

    def __getitem__(self, i):
        if isinstance(i, slice):
            return SimpleDataset(self.xs[i], self.ys[i])
        return self.xs[i], self.ys[i]          # list indexing raises IndexError

    def __iter__(self):
        return zip(self.xs, self.ys)

    def __eq__(self, other):
        if not isinstance(other, SimpleDataset):
            return NotImplemented
        return self.xs == other.xs and self.ys == other.ys

    def __add__(self, other):
        if not isinstance(other, SimpleDataset):
            return NotImplemented
        return SimpleDataset(self.xs + other.xs, self.ys + other.ys)

    def __repr__(self) -> str:
        return f"SimpleDataset(n={len(self)})"


class Pipeline:
    def __init__(self, *steps):
        self.steps = list(steps)

    def __call__(self, x):
        for step in self.steps:
            x = step(x)
        return x

    def __len__(self) -> int:
        return len(self.steps)

    def __getitem__(self, i):
        if isinstance(i, slice):
            return Pipeline(*self.steps[i])
        return self.steps[i]

    def __repr__(self) -> str:
        n = len(self.steps)
        return f"Pipeline({n} step{'' if n == 1 else 's'})"
