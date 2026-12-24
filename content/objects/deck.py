"""Deck: Objects and classes.

Every entry here is checked by tools/verify.py.
"""

TITLE = "Objects and classes"

PREDICT = [
    {"id": "shared-class-list", "topic": "class attributes", "expect": "['sit']",
     "code": (
         "class Dog:\n"
         "    tricks = []\n"
         "    def add(self, t):\n"
         "        self.tricks.append(t)\n"
         "\n"
         "a, b = Dog(), Dog()\n"
         "a.add(\"sit\")\n"
         "result = b.tricks\n"
     ),
     "why": "`tricks` is a class attribute: one list shared by every instance. Appending through `a` shows through `b`."},
    {"id": "instance-shadows-class", "topic": "class attributes", "expect": "(1, 5)",
     "code": (
         "class C:\n"
         "    x = 1\n"
         "\n"
         "c = C()\n"
         "c.x = 5\n"
         "result = (C.x, c.x)\n"
     ),
     "why": "Assigning `c.x` creates an instance attribute that shadows the class attribute; `C.x` is untouched."},
    {"id": "eq-without-hash", "topic": "equality and hashing", "expect": "TypeError",
     "code": (
         "class P:\n"
         "    def __init__(self, v):\n"
         "        self.v = v\n"
         "    def __eq__(self, other):\n"
         "        return self.v == other.v\n"
         "\n"
         "result = {P(1)}\n"
     ),
     "why": "Defining `__eq__` without `__hash__` sets `__hash__` to None, so instances cannot go in a set."},
    {"id": "len-truthiness", "topic": "truthiness", "expect": "False",
     "code": (
         "class Box:\n"
         "    def __init__(self, items):\n"
         "        self.items = items\n"
         "    def __len__(self):\n"
         "        return len(self.items)\n"
         "\n"
         "result = bool(Box([]))\n"
     ),
     "why": "Without `__bool__`, truthiness falls back to `__len__`, and a length of 0 is falsy."},
    {"id": "getitem-iteration", "topic": "iteration protocol", "expect": "[0, 10, 20]",
     "code": (
         "class Seq:\n"
         "    def __getitem__(self, i):\n"
         "        if i >= 3:\n"
         "            raise IndexError\n"
         "        return i * 10\n"
         "\n"
         "result = list(Seq())\n"
     ),
     "why": "With no `__iter__`, Python falls back to `__getitem__` with 0, 1, 2, ... until IndexError."},
    {"id": "property-no-setter", "topic": "properties", "expect": "AttributeError",
     "code": (
         "class T:\n"
         "    @property\n"
         "    def size(self):\n"
         "        return 3\n"
         "\n"
         "t = T()\n"
         "t.size = 4\n"
         "result = t.size\n"
     ),
     "why": "A property with no setter is read-only; assigning to it raises AttributeError."},
    {"id": "super-call", "topic": "inheritance", "expect": "'B+A'",
     "code": (
         "class A:\n"
         "    def hello(self):\n"
         "        return \"A\"\n"
         "\n"
         "class B(A):\n"
         "    def hello(self):\n"
         "        return \"B+\" + super().hello()\n"
         "\n"
         "result = B().hello()\n"
     ),
     "why": "`super().hello()` runs the parent's method, and the child puts its own prefix in front."},
    {"id": "dataclass-eq", "topic": "dataclasses", "expect": "True",
     "code": (
         "from dataclasses import dataclass\n"
         "\n"
         "@dataclass\n"
         "class Pt:\n"
         "    x: int\n"
         "    y: int = 0\n"
         "\n"
         "result = Pt(1) == Pt(1, 0)\n"
     ),
     "why": "A dataclass generates an `__eq__` that compares fields, and `y` defaults to 0 on the left."},
    {"id": "dataclass-identity", "topic": "dataclasses", "expect": "False",
     "code": (
         "from dataclasses import dataclass\n"
         "\n"
         "@dataclass\n"
         "class Pt:\n"
         "    x: int\n"
         "    y: int = 0\n"
         "\n"
         "result = Pt(1) is Pt(1)\n"
     ),
     "why": "Equal is not identical: each call builds a new object, so `is` is False."},
    {"id": "str-falls-back-to-repr", "topic": "repr and str", "expect": "'K()'",
     "code": (
         "class K:\n"
         "    def __repr__(self):\n"
         "        return \"K()\"\n"
         "\n"
         "result = str(K())\n"
     ),
     "why": "Without `__str__`, `str()` falls back to `__repr__`."},
    {"id": "missing-super-init", "topic": "inheritance", "expect": "AttributeError",
     "code": (
         "class Base:\n"
         "    def __init__(self):\n"
         "        self.ready = True\n"
         "\n"
         "class Child(Base):\n"
         "    def __init__(self):\n"
         "        self.name = \"c\"\n"
         "\n"
         "result = Child().ready\n"
     ),
     "why": "`Child.__init__` replaces the parent's and never calls `super().__init__()`, so `ready` is never set."},
    {"id": "callable-object", "topic": "special methods", "expect": "3",
     "code": (
         "class M:\n"
         "    def __call__(self, x):\n"
         "        return x + 1\n"
         "\n"
         "m = M()\n"
         "result = m(m(1))\n"
     ),
     "why": "`__call__` makes an instance callable like a function: m(1) is 2, then m(2) is 3."},
    {"id": "abstract-instantiation", "topic": "abstract classes", "expect": "TypeError",
     "code": (
         "from abc import ABC, abstractmethod\n"
         "\n"
         "class Shape(ABC):\n"
         "    @abstractmethod\n"
         "    def area(self): ...\n"
         "\n"
         "class Square(Shape):\n"
         "    pass\n"
         "\n"
         "result = Square()\n"
     ),
     "why": "A class that still has an abstract method cannot be instantiated, and `Square` never defined `area`."},
    {"id": "classmethod-cls", "topic": "class methods", "expect": "'Sub'",
     "code": (
         "class Cfg:\n"
         "    @classmethod\n"
         "    def make(cls):\n"
         "        return cls()\n"
         "\n"
         "class Sub(Cfg):\n"
         "    pass\n"
         "\n"
         "result = type(Sub.make()).__name__\n"
     ),
     "why": "`cls` is the class the method was called on, here `Sub`. That is why alternative constructors work for subclasses."},
    {"id": "method-chaining", "topic": "methods", "expect": "5",
     "code": (
         "class Acc:\n"
         "    def __init__(self):\n"
         "        self.total = 0\n"
         "    def add(self, x):\n"
         "        self.total += x\n"
         "        return self\n"
         "\n"
         "result = Acc().add(2).add(3).total\n"
     ),
     "why": "`add` returns `self`, so the calls chain on one object."},
    {"id": "frozen-dataclass", "topic": "dataclasses", "expect": "FrozenInstanceError",
     "code": (
         "from dataclasses import dataclass\n"
         "\n"
         "@dataclass(frozen=True)\n"
         "class F:\n"
         "    a: int\n"
         "\n"
         "f = F(1)\n"
         "f.a = 2\n"
         "result = f\n"
     ),
     "why": "A frozen dataclass rejects attribute assignment with FrozenInstanceError, a subclass of AttributeError."},
]

EXERCISES = [
    {"id": "running-stats", "file": "running_stats.py", "title": "Running statistics",
     "mutants": [
         {"id": "naive-variance",
          "edits": [("        self._m2 += delta * (x - self.mean)\n", (
                  "        self._sumsq = getattr(self, '_sumsq', 0.0) + x * x\n"
                  "        self._m2 = self._sumsq - self.count * self.mean * self.mean\n"
              ))],
          "witness": "RunningStats().update_many([1e9 + 1, 1e9 + 2, 1e9 + 3]).variance()\n"},
         {"id": "instance-counter",
          "edits": [("        RunningStats.created += 1          # not self.created += 1 (that would shadow it)", "        self.created += 1")],
          "witness": (
              "before = RunningStats.created\n"
              "RunningStats()\n"
              "RunningStats()\n"
              "RunningStats.created - before\n"
          )},
         {"id": "old-mean",
          "edits": [("        self._m2 += delta * (x - self.mean)", "        self._m2 += delta * delta")],
          "witness": "RunningStats().update_many([1.0, 2.0, 4.0]).variance()\n"},
         {"id": "merge-in-place",
          "edits": [("        out = RunningStats()\n", "        out = self\n")],
          "witness": (
              "a = RunningStats().update_many([1.0, 2.0])\n"
              "b = RunningStats().update_many([3.0])\n"
              "a.merge(b)\n"
              "a.count\n"
          )},
     ]},
    {"id": "special-methods", "file": "special_methods.py", "title": "Special methods",
     "mutants": [
         {"id": "no-copy",
          "edits": [((
                  "        self.xs, self.ys = list(xs), list(ys)\n"
                  "        if"
              ), (
                  "        self.xs, self.ys = xs, ys\n"
                  "        if"
              ))],
          "witness": (
              "xs = [1, 2]\n"
              "d = SimpleDataset(xs, [0, 1])\n"
              "xs.append(3)\n"
              "len(d)\n"
          )},
         {"id": "slice-returns-list",
          "edits": [("            return SimpleDataset(self.xs[i], self.ys[i])", "            return list(zip(self.xs[i], self.ys[i]))")],
          "witness": "type(SimpleDataset([1, 2, 3], [4, 5, 6])[0:2]).__name__\n"},
         {"id": "eq-returns-false",
          "edits": [((
                  "        if not isinstance(other, SimpleDataset):\n"
                  "            return NotImplemented\n"
                  "        return self.xs == other.xs"
              ), (
                  "        if not isinstance(other, SimpleDataset):\n"
                  "            return False\n"
                  "        return self.xs == other.xs"
              ))],
          "witness": (
              "class Anything:\n"
              "    def __eq__(self, other):\n"
              "        return True\n"
              "\n"
              "SimpleDataset([1], [2]) == Anything()\n"
          )},
         {"id": "reversed-steps",
          "edits": [("        for step in self.steps:\n", "        for step in reversed(self.steps):\n")],
          "witness": "Pipeline(lambda x: x + 1, lambda x: x * 2)(3)\n"},
     ]},
    {"id": "properties", "file": "properties.py", "title": "Properties and class methods",
     "mutants": [
         {"id": "unvalidated-init",
          "edits": [("        self.base_lr = base_lr                 # goes through the setter: validated", "        self._base_lr = base_lr")],
          "witness": "StepSchedule(-1.0, 10).base_lr\n"},
         {"id": "hardcoded-class",
          "edits": [("        return cls(d[\"base_lr\"], d[\"step_size\"], d.get(\"gamma\", 0.1))", "        return StepSchedule(d[\"base_lr\"], d[\"step_size\"], d.get(\"gamma\", 0.1))")],
          "witness": (
              "class Warm(StepSchedule):\n"
              "    pass\n"
              "\n"
              "type(Warm.from_dict({\"base_lr\": 0.1, \"step_size\": 2})).__name__\n"
          )},
         {"id": "true-division",
          "edits": [("self.gamma ** (step // self.step_size)", "self.gamma ** (step / self.step_size)")],
          "witness": "StepSchedule(1.0, 10, 0.1)(5)\n"},
     ]},
    {"id": "dataclasses-config", "file": "dataclasses_config.py", "title": "Dataclasses", "uses_files": True,
     "mutants": [
         {"id": "shared-list",
          "edits": [("    tags: list[str] = field(default_factory=list)\n", "    tags: list[str] = field(default_factory=lambda: _SHARED)\n"), ((
                  "@dataclass\n"
                  "class TrainConfig:"
              ), (
                  "_SHARED = []\n"
                  "\n"
                  "\n"
                  "@dataclass\n"
                  "class TrainConfig:"
              ))],
          "witness": (
              "a, b = TrainConfig(), TrainConfig()\n"
              "a.tags.append(\"x\")\n"
              "b.tags\n"
          )},
         {"id": "not-frozen",
          "edits": [("@dataclass(frozen=True)", "@dataclass")],
          "witness": (
              "t = Transition((0.0,), 1, 0.5, (1.0,), False)\n"
              "try:\n"
              "    t.reward = 9.0\n"
              "except Exception:\n"
              "    pass\n"
              "t.reward\n"
          )},
         {"id": "silent-unknown-keys",
          "edits": [((
                  "    if unknown:\n"
                  "        raise ValueError(f\"unknown config keys: {unknown}\")\n"
                  "    return TrainConfig(**data)"
              ), "    return TrainConfig(**{k: v for k, v in data.items() if k not in unknown})")],
          "witness": (
              "from pathlib import Path\n"
              "Path(\"cfg.json\").write_text('{\"lr\": 0.1, \"typo\": 1}')\n"
              "load_config(Path(\"cfg.json\")).lr\n"
          )},
         {"id": "skips-validation",
          "edits": [((
                  "    return replace(cfg, **changes)          # replace calls __init__, so __post_init__ runs"
              ), (
                  "    new = replace(cfg)\n"
                  "    for k, v in changes.items():\n"
                  "        setattr(new, k, v)\n"
                  "    return new"
              ))],
          "witness": "with_overrides(TrainConfig(), lr=-1.0).lr\n"},
     ]},
    {"id": "metrics", "file": "metrics.py", "title": "Inheritance and abstract classes",
     "mutants": [
         {"id": "last-batch-only",
          "edits": [((
                  "        self.correct += sum(p == t for p, t in zip(preds, targets))\n"
                  "        self.total += len(targets)"
              ), (
                  "        self.correct = sum(p == t for p, t in zip(preds, targets))\n"
                  "        self.total = len(targets)"
              ))],
          "witness": (
              "m = Accuracy()\n"
              "m.update([1, 1], [1, 1])\n"
              "m.update([0, 0], [1, 1])\n"
              "m.compute()\n"
          )},
         {"id": "no-reset",
          "edits": [((
                  "    def reset(self) -> None:\n"
                  "        for m in self.metrics:\n"
                  "            m.reset()"
              ), (
                  "    def reset(self) -> None:\n"
                  "        pass"
              ))],
          "witness": (
              "c = MetricCollection(Accuracy())\n"
              "c.update([1], [1])\n"
              "c.reset()\n"
              "c.update([0], [1])\n"
              "c.compute()\n"
          )},
         {"id": "duplicate-names",
          "edits": [((
                  "        if len(set(names)) != len(names):\n"
                  "            raise ValueError(f\"duplicate metric names: {names}\")\n"
              ), "")],
          "witness": "len(MetricCollection(Accuracy(), Accuracy()).metrics)\n"},
     ]},
    {"id": "dataloader", "file": "dataloader.py", "title": "A data loader",
     "mutants": [
         {"id": "same-every-epoch",
          "edits": [("        self._rng = random.Random(seed)\n", "        self._seed = seed\n"), ("            self._rng.shuffle(indices)          # new permutation every epoch", "            random.Random(self._seed).shuffle(indices)")],
          "witness": (
              "loader = DataLoader(list(range(20)), 4, shuffle=True, seed=0)\n"
              "first, second = list(loader), list(loader)\n"
              "first == second\n"
          )},
         {"id": "global-random",
          "edits": [("            self._rng.shuffle(indices)          # new permutation every epoch", "            random.shuffle(indices)")],
          "witness": (
              "a = list(DataLoader(list(range(20)), 4, shuffle=True, seed=1))\n"
              "b = list(DataLoader(list(range(20)), 4, shuffle=True, seed=1))\n"
              "a == b\n"
          )},
         {"id": "wrong-length",
          "edits": [("return n // self.batch_size if self.drop_last else math.ceil(n / self.batch_size)", "return n // self.batch_size")],
          "witness": "len(DataLoader(list(range(5)), 2))\n"},
         {"id": "not-lazy",
          "edits": [("        for start in range(0, len(indices), self.batch_size):", (
                  "        everything = [self.dataset[i] for i in indices]\n"
                  "        for start in range(0, len(indices), self.batch_size):"
              ))],
          "witness": (
              "class Spy:\n"
              "    def __init__(self):\n"
              "        self.seen = []\n"
              "    def __len__(self):\n"
              "        return 6\n"
              "    def __getitem__(self, i):\n"
              "        self.seen.append(i)\n"
              "        return i\n"
              "\n"
              "spy = Spy()\n"
              "next(iter(DataLoader(spy, 2)))\n"
              "len(spy.seen)\n"
          )},
     ]},
    {"id": "cli-logging", "file": "cli_logging.py", "title": "Command line and logging", "uses_files": True,
     "mutants": [
         {"id": "duplicate-handlers",
          "edits": [((
                  "    if not logger.handlers:\n"
                  "        handler"
              ), (
                  "    if True:\n"
                  "        handler"
              ))],
          "witness": (
              "import logging\n"
              "logging.getLogger(\"demo\").handlers.clear()\n"
              "get_logger(\"demo\")\n"
              "get_logger(\"demo\")\n"
              "len(logging.getLogger(\"demo\").handlers)\n"
          )},
         {"id": "file-beats-cli",
          "edits": [("    overrides = {k: v for k, v in cli.items() if v is not None}\n", (
                  "    overrides = {k: v for k, v in cli.items() if v is not None}\n"
                  "    if args.config is not None:\n"
                  "        overrides = {k: v for k, v in overrides.items() if k not in file_values}\n"
              ))],
          "witness": (
              "from pathlib import Path\n"
              "Path(\"run.json\").write_text('{\"lr\": 0.5}')\n"
              "resolve_config([\"--config\", \"run.json\", \"--lr\", \"0.1\"]).lr\n"
          )},
         {"id": "default-beats-file",
          "edits": [("    p.add_argument(\"--lr\", type=float, default=None)", "    p.add_argument(\"--lr\", type=float, default=3e-4)")],
          "witness": (
              "from pathlib import Path\n"
              "Path(\"run.json\").write_text('{\"lr\": 0.5}')\n"
              "resolve_config([\"--config\", \"run.json\"]).lr\n"
          )},
     ]},
    {"id": "split", "file": "split.py", "title": "Train, validation and test split",
     "mutants": [
         {"id": "shuffles-input",
          "edits": [("    shuffled = list(items)\n", "    shuffled = items\n")]},
         {"id": "loses-items",
          "edits": [("    test = shuffled[n_train + n_val:]\n", "    test = shuffled[n_train + n_val:n_train + n_val + int(n * ratios[2])]\n")]},
         {"id": "overlap",
          "edits": [("    val = shuffled[n_train:n_train + n_val]\n", "    val = shuffled[max(n_train - 1, 0):n_train + n_val]\n")]},
         {"id": "ignores-seed",
          "edits": [("    random.Random(seed).shuffle(shuffled)\n", "    random.shuffle(shuffled)\n")]},
         {"id": "no-shuffle",
          "edits": [("    random.Random(seed).shuffle(shuffled)\n", "")]},
     ]},
    {"id": "early-stopping", "file": "early_stopping.py", "title": "Early stopping",
     "mutants": [
         {"id": "max-sign",
          "edits": [("        return value > self.best + self.min_delta", "        return value > self.best - self.min_delta")],
          "witness": (
              "e = EarlyStopping(patience=1, mode=\"max\", min_delta=0.5)\n"
              "e.step(1.0)\n"
              "e.step(1.2)\n"
          )},
         {"id": "no-reset-on-improvement",
          "edits": [((
                  "            self.best = value\n"
                  "            self.bad_epochs = 0\n"
              ), "            self.best = value\n")],
          "witness": (
              "e = EarlyStopping(patience=2)\n"
              "[e.step(v) for v in (1.0, 1.0, 0.5, 0.5)]\n"
          )},
         {"id": "late-stop",
          "edits": [("        return self.bad_epochs >= self.patience", "        return self.bad_epochs > self.patience")],
          "witness": (
              "e = EarlyStopping(patience=2)\n"
              "[e.step(v) for v in (1.0, 1.0, 1.0)]\n"
          )},
     ]},
    {"id": "replay-buffer", "file": "replay_buffer.py", "title": "A replay buffer",
     "mutants": [
         {"id": "overwrites-newest",
          "edits": [("            self._data[self._next] = item    # overwrite the oldest", "            self._data[-1] = item")],
          "witness": (
              "b = ReplayBuffer(3, seed=0)\n"
              "for i in range(5):\n"
              "    b.add(i)\n"
              "sorted(b.sample(3))\n"
          )},
         {"id": "with-replacement",
          "edits": [("        return self._rng.sample(self._data, batch_size)", "        return [self._rng.choice(self._data) for _ in range(batch_size)]")],
          "witness": (
              "b = ReplayBuffer(5, seed=0)\n"
              "for i in range(5):\n"
              "    b.add(i)\n"
              "len(set(b.sample(5)))\n"
          )},
         {"id": "global-random",
          "edits": [("        return self._rng.sample(self._data, batch_size)", "        return random.sample(self._data, batch_size)")],
          "witness": (
              "a, b = ReplayBuffer(50, seed=1), ReplayBuffer(50, seed=1)\n"
              "for i in range(50):\n"
              "    a.add(i)\n"
              "    b.add(i)\n"
              "a.sample(10) == b.sample(10)\n"
          )},
     ]},
    {"id": "lru-cache", "file": "lru_cache.py", "title": "An LRU cache",
     "mutants": [
         {"id": "get-no-refresh",
          "edits": [("        self._d.move_to_end(key)            # mark as most recently used\n", "")],
          "witness": (
              "c = LRUCache(2)\n"
              "c.put(1, 10)\n"
              "c.put(2, 20)\n"
              "c.get(1)\n"
              "c.put(3, 30)\n"
              "c.get(1)\n"
          )},
         {"id": "put-no-refresh",
          "edits": [((
                  "        if key in self._d:\n"
                  "            self._d.move_to_end(key)\n"
                  "        self._d[key] = value"
              ), "        self._d[key] = value")],
          "witness": (
              "c = LRUCache(2)\n"
              "c.put(1, 10)\n"
              "c.put(2, 20)\n"
              "c.put(1, 11)\n"
              "c.put(3, 30)\n"
              "c.get(1)\n"
          )},
         {"id": "list-based",
          "edits": [("        self._d: OrderedDict = OrderedDict()", (
                  "        self._d: OrderedDict = OrderedDict()\n"
                  "        self._order = []"
              )), ("        self._d.move_to_end(key)            # mark as most recently used\n", (
                  "        self._order.remove(key)\n"
                  "        self._order.append(key)\n"
                  "        self._d.move_to_end(key)\n"
              )), ((
                  "        if key in self._d:\n"
                  "            self._d.move_to_end(key)\n"
                  "        self._d[key] = value"
              ), (
                  "        if key in self._d:\n"
                  "            self._order.remove(key)\n"
                  "            self._d.move_to_end(key)\n"
                  "        self._order.append(key)\n"
                  "        self._d[key] = value"
              )), ("            self._d.popitem(last=False)      # evict least recently used", "            self._d.pop(self._order.pop(0))")],
          "hunt": False, "note": "Performance bug: same behaviour, but get and put now walk a list, O(n) instead of O(1)."},
     ]},
]

VERIFY = [
    {"id": "split", "mode": "hidden", "exercise": "split", "title": "A dataset split: tests from a specification",
     "instructions": "You cannot see the code, only the specification. Write assert lines for train_val_test_split. They must pass on the correct version, and each of the five hidden buggy versions must break at least one of them.",
     "model_tests": (
         "xs = list(range(10))\n"
         "train, val, test = train_val_test_split(xs)\n"
         "assert xs == list(range(10))\n"
         "assert not set(train) & set(val)\n"
         "assert len(train_val_test_split(list(range(7)))[2]) == 2\n"
         "assert train_val_test_split(list(range(50)), seed=3) == train_val_test_split(list(range(50)), seed=3)\n"
         "assert train_val_test_split(list(range(50)))[0] != list(range(40))\n"
     ),
     "kills": {"shuffles-input": "xs = list(range(10))\ntrain_val_test_split(xs)\nassert xs == list(range(10))\n",
               "overlap": "train, val, test = train_val_test_split(list(range(10)))\nassert not set(train) & set(val)\n",
               "loses-items": "assert len(train_val_test_split(list(range(7)))[2]) == 2\n",
               "ignores-seed": "assert train_val_test_split(list(range(50)), seed=3) == train_val_test_split(list(range(50)), seed=3)\n",
               "no-shuffle": "assert train_val_test_split(list(range(50)))[0] != list(range(40))\n"}},
]

EXPLAIN = [
    {"id": "self-and-attributes", "question": "What is `self`, and what is the difference between a class attribute and an instance attribute?",
     "answer": (
         "`self` is the instance the method was called on; `obj.method(x)` is executed as `Class.method(obj, x)`. An instance attribute is set on `self`, usually in `__init__`, and each object has its own. A class attribute is defined in the class body and shared by all instances. That is fine for constants, but a mutable class attribute, like a list, is a classic bug, because every instance appends to the same list. Assigning `obj.x = ...` always creates or changes an instance attribute and shadows the class attribute for that object only.\n"
     )},
    {"id": "calling-a-model", "question": "What happens when you call `model(x)` in PyTorch?",
     "answer": (
         "`model(x)` calls `nn.Module.__call__`, which runs any registered forward pre-hooks, then my `forward` method, then forward hooks, and returns the result. That is why we call the module rather than `model.forward(x)` directly: calling `forward` skips the hooks, which some tools rely on. In plain Python terms, any object whose class defines `__call__` can be called like a function.\n"
     )},
    {"id": "dataset-and-dataloader", "question": "What does a PyTorch `Dataset` need to implement, and what does the `DataLoader` do with it?",
     "answer": (
         "A map-style `Dataset` needs `__len__` and `__getitem__(i)`, which returns one sample. The `DataLoader` is an iterable around it: on each epoch it creates an iterator that generates indices, shuffled if requested, groups them into batches, fetches the samples with `__getitem__`, possibly in worker processes, and merges them with a `collate_fn` into batched tensors. Keeping these responsibilities separate means a dataset only knows how to load one item.\n"
     )},
    {"id": "property-classmethod-staticmethod", "question": "When do you use `@property`, `@classmethod` and `@staticmethod`?",
     "answer": (
         "`@property` makes a method look like an attribute. I use it for computed values that must stay consistent, like `std` derived from the variance, or to validate assignments with a setter. `@classmethod` receives the class as `cls` and is the standard way to write alternative constructors, like `from_dict` or `from_pretrained`; because it calls `cls(...)`, it also works for subclasses. `@staticmethod` is a plain function that lives in the class namespace because it belongs there logically, and it needs neither the instance nor the class.\n"
     )},
    {"id": "dataclass", "question": "What does `@dataclass` generate? Why can't you write `tags: list = []`?",
     "answer": (
         "From the annotated fields it generates `__init__`, `__repr__` and `__eq__`, and with options also ordering methods, or immutability plus `__hash__` with `frozen=True`. A mutable default like `[]` would be shared by every instance, the same bug as a mutable default argument, so dataclasses refuse it with a `ValueError` and require `field(default_factory=list)`, which builds a new list for each instance. Validation goes in `__post_init__`.\n"
     )},
    {"id": "eq-and-hash", "question": "If you define `__eq__`, what happens to `__hash__`, and why?",
     "answer": (
         "Python sets `__hash__` to `None`, so instances become unhashable and cannot be dict keys or set members. The rule is that objects which compare equal must have equal hashes; Python cannot know which hash matches my definition of equality, so it disables hashing instead of silently breaking dictionaries. If I need hashing, I define `__hash__` from the same fields that `__eq__` uses, and those fields must not change, which is exactly what a frozen dataclass gives me.\n"
     )},
    {"id": "inheritance-vs-composition", "question": "Inheritance or composition? Give an ML example.",
     "answer": (
         "Inheritance models an \"is a\" relationship and shares an interface: `Accuracy` is a `Metric`, and every PyTorch model is an `nn.Module`. Composition models a \"has a\" relationship: a `Trainer` has a model, an optimizer and a data loader, and `nn.Sequential` has a list of layers. I keep inheritance hierarchies shallow and prefer composition for combining behaviour, because deep hierarchies couple classes tightly and make changes risky.\n"
     )},
    {"id": "abstract-base-classes", "question": "What is an abstract base class good for?",
     "answer": (
         "An ABC defines an interface: methods marked with `@abstractmethod` must be implemented by subclasses, and a class with unimplemented abstract methods cannot be instantiated. So the error appears immediately, when the object is created, instead of much later when a missing method is first called, maybe hours into a training run. It also documents what a new metric, model or environment must provide.\n"
     )},
    {"id": "super-init", "question": "Why does every PyTorch model call `super().__init__()` first?",
     "answer": (
         "`nn.Module.__init__` sets up the internal registries for parameters, buffers and submodules. When I later write `self.fc = nn.Linear(...)`, the module's `__setattr__` registers the layer in those registries, so `model.parameters()` can find it, and `.to(device)` and `state_dict()` include it. If `super().__init__()` was not called, those registries do not exist, and the first such assignment fails with an error.\n"
     )},
    {"id": "src-layout", "question": "What is the src layout, and why use it?",
     "answer": (
         "The importable package lives in `src/<name>/` instead of the repository root, with tests in a separate `tests/` folder. Because the package is not importable from the root, tests can only import the installed version, so packaging mistakes, like a missing file, show up in the tests and not for users. Together with `pyproject.toml` and an editable install, it is the current standard for distributable Python projects.\n"
     )},
    {"id": "logging-vs-print", "question": "Why use `logging` instead of `print`?",
     "answer": (
         "Logging has levels, so I can show only warnings in production and debug messages while developing, without changing code. It has named loggers per module, configurable handlers to send output to files or monitoring systems, and formatters that add timestamps and module names. Library code should never print; it logs, and the application decides where messages go. A common bug is adding a handler every time a logger is requested, which duplicates every line.\n"
     )},
    {"id": "good-tests", "question": "How do you make a test suite good, not just large?",
     "answer": (
         "Each test checks one behaviour and is named after it. The suite covers edge cases: empty input, a single element, ties, invalid input, and the error messages. Randomized inputs are compared against a slow but obviously correct reference implementation. And I check that the tests actually catch bugs, for example by introducing deliberate mistakes, which is called mutation testing, and making sure some test fails. I use fixtures for shared setup and `parametrize` to cover many inputs without duplicating code.\n"
     )},
]

WRITE = [
    {"id": "split", "title": "Write the split from its specification", "file": "split.py", "against": "split",
     "instructions": "Write train_val_test_split so that it meets the specification. The checks stay hidden; you see their names and which ones fail.",
     "spec": "docstring", "starter": (
         "import random\n"
         "\n"
         "\n"
         "def train_val_test_split(items: list, ratios: tuple[float, float, float] = (0.8, 0.1, 0.1),\n"
         "                         seed: int = 0) -> tuple[list, list, list]:\n"
         "    raise NotImplementedError\n"
     ), "prelude": "",
     "checks": [
         ("the sizes follow the ratios, and test takes the rest", (
             "train, val, test = train_val_test_split(list(range(100)))\n"
             "assert (len(train), len(val), len(test)) == (80, 10, 10)\n"
             "train, val, test = train_val_test_split(list(range(7)))\n"
             "assert (len(train), len(val), len(test)) == (5, 0, 2)\n")),
         ("every item lands in exactly one part", (
             "train, val, test = train_val_test_split(list(range(30)), (0.5, 0.3, 0.2))\n"
             "assert sorted(train + val + test) == list(range(30))\n")),
         ("the input list is left alone", (
             "xs = list(range(20))\n"
             "train_val_test_split(xs)\n"
             "assert xs == list(range(20))\n")),
         ("the same seed gives the same split, another seed another split", (
             "a = train_val_test_split(list(range(50)), seed=3)\n"
             "assert a == train_val_test_split(list(range(50)), seed=3)\n"
             "assert a != train_val_test_split(list(range(50)), seed=4)\n")),
         ("the items are shuffled", "assert train_val_test_split(list(range(50)))[0] != list(range(40))\n"),
         ("the global random state is not touched", (
             "import random\n"
             "random.seed(1)\n"
             "expected = random.random()\n"
             "random.seed(1)\n"
             "train_val_test_split(list(range(10)))\n"
             "assert random.random() == expected\n")),
         ("bad ratios raise ValueError", (
             "for bad in [(0.5, 0.5, 0.5), (1.2, -0.1, -0.1), (0.5, 0.5)]:\n"
             "    try:\n"
             "        train_val_test_split([1, 2, 3], bad)\n"
             "    except ValueError:\n"
             "        continue\n"
             "    raise AssertionError(f\"{bad} was accepted\")\n")),
     ]},
]
