"""Deck: Idiomatic Python.

Every entry here is checked by tools/verify.py.
"""

TITLE = "Idiomatic Python"

PREDICT = [
    {"id": "generator-once", "topic": "generators", "expect": "(5, 0)",
     "code": (
         "g = (x * x for x in range(3))\n"
         "a = sum(g)\n"
         "b = sum(g)\n"
         "result = (a, b)\n"
     ),
     "why": "A generator can be consumed once. The second `sum` finds it exhausted and adds up nothing."},
    {"id": "counter-most-common", "topic": "Counter", "expect": "[('a', 3), ('n', 2)]",
     "code": (
         "from collections import Counter\n"
         "result = Counter(\"banana\").most_common(2)\n"
     ),
     "why": "`most_common` orders by count, highest first: 'a' appears three times, 'n' twice."},
    {"id": "counter-ties", "topic": "Counter", "expect": "[('b', 2)]",
     "code": (
         "from collections import Counter\n"
         "result = Counter([\"b\", \"a\", \"b\", \"a\"]).most_common(1)\n"
     ),
     "why": "On a tie, `most_common` keeps first-seen order, and 'b' was counted first."},
    {"id": "defaultdict-read", "topic": "defaultdict", "expect": "1",
     "code": (
         "from collections import defaultdict\n"
         "d = defaultdict(int)\n"
         "if d[\"x\"] == 0:\n"
         "    pass\n"
         "result = len(d)\n"
     ),
     "why": "Merely reading a missing key from a `defaultdict` creates it. The comparison inserted 'x'."},
    {"id": "late-binding", "topic": "closures", "expect": "[2, 2, 2]",
     "code": (
         "fs = [lambda: i for i in range(3)]\n"
         "result = [f() for f in fs]\n"
     ),
     "why": "A closure looks its names up when it is called, not when it is defined. By then the loop is over and `i` is 2."},
    {"id": "groupby-consecutive", "topic": "itertools", "expect": "[1, 2, 1]",
     "code": (
         "import itertools\n"
         "result = [key for key, _ in itertools.groupby([1, 1, 2, 1])]\n"
     ),
     "why": "`groupby` groups consecutive equal items only. The last 1 starts a new group."},
    {"id": "sort-case", "topic": "sorting", "expect": "['A', 'B', 'a', 'b']",
     "code": "result = sorted([\"b\", \"A\", \"a\", \"B\"])\n",
     "why": "Strings compare by code point, and every uppercase letter comes before every lowercase one."},
    {"id": "sort-stable", "topic": "sorting", "expect": "['a', 'bb', 'dd', 'ccc']",
     "code": "result = sorted([\"bb\", \"a\", \"ccc\", \"dd\"], key=len)\n",
     "why": "`sorted` is stable: 'bb' and 'dd' have the same key and keep their original order."},
    {"id": "star-unpack-string", "topic": "unpacking", "expect": "['e', 'l', 'l', 'o']",
     "code": (
         "first, *rest = \"hello\"\n"
         "result = rest\n"
     ),
     "why": "A starred target always collects a list, even when a string is being unpacked."},
    {"id": "dict-merge-order", "topic": "dictionaries", "expect": "{'a': 3, 'b': 2}",
     "code": "result = {**{\"a\": 1, \"b\": 2}, **{\"a\": 3}}\n",
     "why": "The later value wins, but a key keeps the position where it first appeared."},
    {"id": "generator-return", "topic": "generators", "expect": "[1]",
     "code": (
         "def gen():\n"
         "    yield 1\n"
         "    return 5\n"
         "\n"
         "result = list(gen())\n"
     ),
     "why": "`return` in a generator just ends it. The value travels on StopIteration, and `list` ignores it."},
    {"id": "comprehension-scope", "topic": "scope", "expect": "10",
     "code": (
         "x = 10\n"
         "squares = [x * x for x in range(3)]\n"
         "result = x\n"
     ),
     "why": "A comprehension has its own scope; its loop variable does not leak into the enclosing one."},
    {"id": "decorator-name", "topic": "decorators", "expect": "'wrapper'",
     "code": (
         "def deco(f):\n"
         "    def wrapper(*args):\n"
         "        return f(*args)\n"
         "    return wrapper\n"
         "\n"
         "@deco\n"
         "def hello():\n"
         "    pass\n"
         "\n"
         "result = hello.__name__\n"
     ),
     "why": "Without `functools.wraps`, the decorated name now refers to the inner function, name and all."},
    {"id": "dict-comprehension-collision", "topic": "dictionaries", "expect": "{1: 'b'}",
     "code": "result = {v: k for k, v in {\"a\": 1, \"b\": 1}.items()}\n",
     "why": "Keys are unique. Both items land on key 1, and the last one written wins."},
    {"id": "heapify-min", "topic": "heapq", "expect": "1",
     "code": (
         "import heapq\n"
         "h = [5, 1, 4]\n"
         "heapq.heapify(h)\n"
         "result = h[0]\n"
     ),
     "why": "`heapify` rearranges the list so that its smallest item sits at index 0."},
    {"id": "any-short-circuit", "topic": "short-circuiting", "expect": "True",
     "code": "result = any(x > 2 for x in [1, 5, \"a\"])\n",
     "why": "`any` stops at the first truthy value, so `\"a\" > 2` is never evaluated."},
    {"id": "all-empty", "topic": "truthiness", "expect": "True",
     "code": "result = all([])\n",
     "why": "`all` of nothing is True: no element fails the test."},
    {"id": "zip-same-iterator", "topic": "iterators", "expect": "[(1, 2)]",
     "code": (
         "it = iter([1, 2, 3])\n"
         "result = list(zip(it, it))\n"
     ),
     "why": "Both arguments are the same iterator, so `zip` draws items in pairs; the leftover 3 is dropped."},
    {"id": "reduce-left", "topic": "functools", "expect": "5",
     "code": (
         "from functools import reduce\n"
         "result = reduce(lambda a, b: a - b, [10, 3, 2])\n"
     ),
     "why": "`reduce` folds from the left: (10 - 3) - 2."},
    {"id": "unbound-local", "topic": "scope", "expect": "UnboundLocalError",
     "code": (
         "def outer():\n"
         "    n = 0\n"
         "    def inner():\n"
         "        n += 1\n"
         "        return n\n"
         "    return inner()\n"
         "\n"
         "result = outer()\n"
     ),
     "why": "`n += 1` makes `n` local to `inner`, so it is read before it has a value. `nonlocal n` is the fix."},
    {"id": "match-first-case", "topic": "match", "expect": "'y=0'",
     "code": (
         "def f(p):\n"
         "    match p:\n"
         "        case (0, y):\n"
         "            return f\"y={y}\"\n"
         "        case (x, 0):\n"
         "            return f\"x={x}\"\n"
         "        case _:\n"
         "            return \"other\"\n"
         "\n"
         "result = f((0, 0))\n"
     ),
     "why": "Cases are tried in order and the first match wins; (0, 0) already fits `(0, y)`."},
    {"id": "deque-maxlen", "topic": "deque", "expect": "[0, 1, 2]",
     "code": (
         "from collections import deque\n"
         "q = deque([1, 2, 3], maxlen=3)\n"
         "q.appendleft(0)\n"
         "result = list(q)\n"
     ),
     "why": "A full bounded deque drops from the opposite end: `appendleft` pushes 3 out on the right."},
    {"id": "islice-shared", "topic": "iterators", "expect": "2",
     "code": (
         "import itertools\n"
         "g = itertools.count()\n"
         "first_two = list(itertools.islice(g, 2))\n"
         "result = next(g)\n"
     ),
     "why": "`islice` consumed 0 and 1 from the shared iterator; the next value is 2."},
    {"id": "generator-object", "topic": "generators", "expect": "'generator'",
     "code": (
         "def countdown(n):\n"
         "    while n > 0:\n"
         "        yield n\n"
         "        n -= 1\n"
         "\n"
         "g = countdown(3)\n"
         "result = type(g).__name__\n"
     ),
     "why": "Calling a function that contains `yield` runs none of its body; it returns a generator object."},
]

EXERCISES = [
    {"id": "comprehensions", "file": "comprehensions.py", "title": "Comprehensions",
     "mutants": [
         {"id": "no-strict",
          "edits": [("zip(*matrix, strict=True)", "zip(*matrix)")],
          "witness": "transpose([[1, 2], [3]])\n"},
         {"id": "filters-negatives",
          "edits": [("[x if x > 0 else 0 for x in xs]", "[x for x in xs if x > 0]")],
          "witness": "relu([-1.0, 2.0])\n"},
     ]},
    {"id": "generators", "file": "generators.py", "title": "Generators",
     "mutants": [
         {"id": "not-lazy",
          "edits": [((
                  "    batch = []\n"
                  "    for item in items:"
              ), (
                  "    batch = []\n"
                  "    items = list(items)\n"
                  "    for item in items:"
              ))],
          "hunt": False, "note": "Laziness bug: the natural experiment feeds it an endless iterator, which would hang the page."},
         {"id": "drops-last-batch",
          "edits": [((
                  "    if batch:\n"
                  "        yield batch\n"
              ), "")],
          "witness": "list(batched([1, 2, 3], 2))\n"},
         {"id": "starts-at-one",
          "edits": [("    a, b = 0, 1\n", "    a, b = 1, 1\n")],
          "witness": (
              "import itertools\n"
              "list(itertools.islice(fibonacci(), 3))\n"
          )},
         {"id": "keeps-comments",
          "edits": [("        if text and not text.startswith(\"#\"):", "        if text:")],
          "witness": "list(read_floats([\"1.5\", \"# note\"]))\n"},
     ]},
    {"id": "counting-grouping", "file": "counting_grouping.py", "title": "Counting and grouping",
     "mutants": [
         {"id": "unsorted-groups",
          "edits": [("return sorted(sorted(g) for g in groups.values())", "return sorted(groups.values())")],
          "witness": "anagram_groups([\"tea\", \"eat\"])\n"},
         {"id": "ties-reversed",
          "edits": [("kept.sort(key=lambda w: (-counts[w], w))", "kept.sort(key=lambda w: (counts[w], w), reverse=True)")],
          "witness": "build_vocab([\"b a\"])\n"},
         {"id": "strict-min-count",
          "edits": [("if c >= min_count]", "if c > min_count]")],
          "witness": "build_vocab([\"a a b\"], min_count=2)\n"},
         {"id": "sorted-envs",
          "edits": [("return {env: sums[env] / counts[env] for env in sums}", "return {env: sums[env] / counts[env] for env in sorted(sums)}")],
          "witness": "list(mean_return_by_env([EpisodeResult(\"b\", 1.0, 1), EpisodeResult(\"a\", 2.0, 1)]))\n"},
     ]},
    {"id": "heap-bisect-deque", "file": "heap_bisect_deque.py", "title": "heapq, bisect and deque",
     "mutants": [
         {"id": "ascending",
          "edits": [("    out.reverse()\n", "")],
          "witness": "k_largest([1, 5, 3], 2)\n"},
         {"id": "drops-last-item",
          "edits": [("if pos + 1 < len(lists[i]):", "if pos + 2 < len(lists[i]):")],
          "witness": "merge_sorted([[1, 4], [2]])\n"},
         {"id": "bisect-left",
          "edits": [("bisect.bisect_right(_BREAKPOINTS, score)", "bisect.bisect_left(_BREAKPOINTS, score)")],
          "witness": "letter_grade(60)\n"},
         {"id": "negative-slice",
          "edits": [((
                  "    if n <= 0:\n"
                  "        return []\n"
                  "    return list(deque(items, maxlen=n))"
              ), "    return list(items)[-n:]")],
          "witness": "last_n([1, 2, 3], 0)\n"},
     ]},
    {"id": "sorting-functools", "file": "sorting_functools.py", "title": "Sorting and functools",
     "mutants": [
         {"id": "reverse-flag",
          "edits": [("key=lambda r: (-r[\"grade\"], r[\"age\"], r[\"name\"])", "key=lambda r: (r[\"grade\"], r[\"age\"], r[\"name\"]), reverse=True")],
          "witness": (
              "rank_students([{\"name\": \"a\", \"grade\": 90, \"age\": 20}, {\"name\": \"b\", \"grade\": 90, \"age\": 19}])\n"
          )},
         {"id": "left-to-right",
          "edits": [("lambda f, g: lambda x: f(g(x))", "lambda f, g: lambda x: g(f(x))")],
          "witness": "compose(lambda x: x + 1, lambda x: x * 2)(3)\n"},
         {"id": "no-cache",
          "edits": [((
                  "    @lru_cache(maxsize=None)\n"
                  "    def paths_from"
              ), "    def paths_from")],
          "hunt": False, "note": "Performance bug: same results without the cache, only slower."},
         {"id": "lambda-not-partial",
          "edits": [("to_signed_unit = partial(min_max_scale, lo=-1.0, hi=1.0)", "to_signed_unit = lambda xs: min_max_scale(xs, -1.0, 1.0)")],
          "hunt": False, "note": "The requirement is about how the function is built (functools.partial); you read that, you do not probe it."},
     ]},
    {"id": "itertools-tools", "file": "itertools_tools.py", "title": "itertools",
     "mutants": [
         {"id": "empty-grid",
          "edits": [("    keys = list(grid)\n", (
                  "    keys = list(grid)\n"
                  "    if not keys:\n"
                  "        return []\n"
              ))],
          "witness": "param_grid({})\n"},
         {"id": "running-max",
          "edits": [("itertools.accumulate(losses, min)", "itertools.accumulate(losses, max)")],
          "witness": "best_so_far([3.0, 1.0, 2.0])\n"},
     ]},
    {"id": "decorators", "file": "decorators.py", "title": "Closures and decorators",
     "mutants": [
         {"id": "catches-everything",
          "edits": [("                except exceptions:", "                except Exception:")],
          "witness": (
              "calls = []\n"
              "\n"
              "@retry(3, exceptions=(KeyError,))\n"
              "def boom():\n"
              "    calls.append(1)\n"
              "    raise ValueError(\"x\")\n"
              "\n"
              "try:\n"
              "    boom()\n"
              "except ValueError:\n"
              "    pass\n"
              "len(calls)\n"
          )},
         {"id": "no-wraps",
          "edits": [((
                  "    @functools.wraps(func)\n"
                  "    def wrapper(*args, **kwargs):\n"
                  "        wrapper.calls += 1"
              ), (
                  "    def wrapper(*args, **kwargs):\n"
                  "        wrapper.calls += 1"
              ))],
          "witness": (
              "@count_calls\n"
              "def greet():\n"
              "    return 1\n"
              "\n"
              "greet.__name__\n"
          )},
         {"id": "late-binding",
          "edits": [("[lambda x, i=i: x * i for i in range(n)]", "[lambda x: x * i for i in range(n)]")],
          "witness": "[f(10) for f in make_multipliers(3)]\n"},
     ]},
    {"id": "context-managers", "file": "context_managers.py", "title": "Context managers", "uses_files": True,
     "mutants": [
         {"id": "no-finally",
          "edits": [((
                  "    try:\n"
                  "        yield obj\n"
                  "    finally:\n"
                  "        if old"
              ), (
                  "    yield obj\n"
                  "    if True:\n"
                  "        if old"
              ))],
          "witness": (
              "class Config:\n"
              "    debug = False\n"
              "\n"
              "try:\n"
              "    with temporary_attr(Config, \"debug\", True):\n"
              "        raise RuntimeError(\"x\")\n"
              "except RuntimeError:\n"
              "    pass\n"
              "Config.debug\n"
          )},
         {"id": "writes-in-place",
          "edits": [("    f = open(tmp, \"w\", encoding=encoding)", (
                  "    tmp = path\n"
                  "    f = open(tmp, \"w\", encoding=encoding)"
              ))],
          "witness": (
              "from pathlib import Path\n"
              "p = Path(\"out.txt\")\n"
              "p.write_text(\"old\")\n"
              "try:\n"
              "    with atomic_write(p) as f:\n"
              "        f.write(\"new\")\n"
              "        raise RuntimeError(\"x\")\n"
              "except RuntimeError:\n"
              "    pass\n"
              "p.exists() and p.read_text()\n"
          )},
         {"id": "except-exception",
          "edits": [("    except BaseException:", "    except Exception:")],
          "witness": (
              "from pathlib import Path\n"
              "try:\n"
              "    with atomic_write(Path(\"out.txt\")) as f:\n"
              "        raise KeyboardInterrupt\n"
              "except KeyboardInterrupt:\n"
              "    pass\n"
              "sorted(p.name for p in Path(\".\").iterdir())\n"
          )},
     ]},
    {"id": "type-hints", "file": "type_hints.py", "title": "Type hints",
     "mutants": [
         {"id": "wrong-hint",
          "edits": [("def mean_or_none(xs: list[float]) -> float | None:", "def mean_or_none(xs: list[int]) -> float | None:")],
          "hunt": False, "note": "A wrong type hint changes nothing at run time; a type checker finds it, an experiment does not."},
     ]},
    {"id": "unpacking-match", "file": "unpacking_match.py", "title": "Unpacking and match",
     "mutants": [
         {"id": "unguarded-say",
          "edits": [("        case [\"say\", *words] if words:", "        case [\"say\", *words]:")],
          "witness": "parse_command(\"say\")\n"},
         {"id": "unguarded-move",
          "edits": [((
                  "        case [\"move\", x, y] if _is_int(x) and _is_int(y):\n"
                  "            return (\"move\", int(x), int(y))"
              ), (
                  "        case [\"move\", x, y]:\n"
                  "            try:\n"
                  "                return (\"move\", int(x), int(y))\n"
                  "            except ValueError:\n"
                  "                return (\"move\", x, y)"
              ))],
          "witness": "parse_command(\"move a b\")\n"},
     ]},
    {"id": "merge-intervals", "file": "merge_intervals.py", "title": "Merging intervals",
     "mutants": [
         {"id": "unsorted-input",
          "edits": [("for start, end in sorted(intervals):", "for start, end in intervals:")],
          "witness": "merge_intervals([(5, 6), (1, 2)])\n"},
         {"id": "touching-not-merged",
          "edits": [("if merged and start <= merged[-1][1]:", "if merged and start < merged[-1][1]:")],
          "witness": "merge_intervals([(1, 2), (2, 3)])\n"},
         {"id": "sorts-input",
          "edits": [("for start, end in sorted(intervals):", (
                  "intervals.sort()\n"
                  "    for start, end in intervals:"
              ))],
          "witness": (
              "xs = [(5, 6), (1, 2)]\n"
              "merge_intervals(xs)\n"
              "xs\n"
          )},
         {"id": "no-validation",
          "edits": [((
                  "        if start > end:\n"
                  "            raise ValueError(f\"invalid interval ({start}, {end})\")\n"
              ), "        pass\n")],
          "witness": "merge_intervals([(3, 1)])\n"},
     ]},
    {"id": "top-k", "file": "top_k.py", "title": "Top-k frequent words",
     "mutants": [
         {"id": "ties-reversed",
          "edits": [("ranked = sorted(counts, key=lambda w: (-counts[w], w))", "ranked = sorted(counts, key=lambda w: (counts[w], w), reverse=True)")],
          "witness": "top_k_frequent([\"b\", \"a\"], 2)\n"},
         {"id": "negative-k",
          "edits": [((
                  "    if k <= 0:\n"
                  "        return []\n"
                  "    counts = Counter(words)                                   # O(n)"
              ), (
                  "    if k == 0:\n"
                  "        return []\n"
                  "    counts = Counter(words)                                   # O(n)"
              ))],
          "witness": "top_k_frequent([\"a\", \"b\"], -1)\n"},
     ]},
    {"id": "moving-average", "file": "moving_average.py", "title": "Moving average over a stream",
     "mutants": [
         {"id": "divides-by-window",
          "edits": [("        yield total / len(buf)", "        yield total / window")],
          "witness": "list(moving_average([2, 4], 10))\n"},
         {"id": "resums-every-step",
          "edits": [((
                  "        if len(buf) == window:\n"
                  "            total -= buf[0]           # value about to be evicted\n"
                  "        buf.append(x)\n"
                  "        total += x\n"
                  "        yield total / len(buf)"
              ), (
                  "        buf.append(x)\n"
                  "        yield sum(buf) / len(buf)"
              ))],
          "hunt": False, "note": "Performance bug: re-summing the window gives the same averages, only slower."},
     ]},
]

VERIFY = []

EXPLAIN = [
    {"id": "comprehension-vs-generator", "question": "What is the difference between a list comprehension and a generator expression?",
     "answer": (
         "A list comprehension builds the whole list in memory immediately. A generator expression, written with parentheses, produces items lazily, one at a time, when they are requested. So the generator uses constant memory, but it can be iterated only once. I use a generator expression when the result is consumed in a single pass, for example `sum(x * x for x in xs)`, and a list when I need indexing, the length, or several passes.\n"
     )},
    {"id": "generators-yield", "question": "What is a generator, and how does `yield` work?",
     "answer": (
         "A generator function contains `yield`. Calling it does not run the body; it returns a generator object. Each `next()` runs the body until the next `yield`, hands out that value, and freezes the function's state, including local variables and the position in the code. The next call resumes from there. When the function returns, the generator raises `StopIteration`, which ends a `for` loop.\n"
         "\n"
         "```python\n"
         ">>> def gen():\n"
         "...     print(\"start\")\n"
         "...     yield 1\n"
         "...     yield 2\n"
         ">>> g = gen()\n"
         ">>> next(g)\n"
         "start\n"
         "1\n"
         "```\n"
     )},
    {"id": "iterable-vs-iterator", "question": "What is the difference between an iterable and an iterator?",
     "answer": (
         "An iterable is anything you can loop over; it has `__iter__`, which returns a new iterator. An iterator is the object that keeps the position; it has `__next__` and returns itself from `__iter__`. A list is iterable but not an iterator, so you can loop over it many times. A generator is an iterator, so it is exhausted after one pass. That is also why a PyTorch DataLoader is an iterable: each epoch's `for` loop creates a fresh iterator.\n"
     )},
    {"id": "counter-defaultdict-deque", "question": "When would you use `Counter`, `defaultdict` and `deque`?",
     "answer": (
         "`Counter` for counting and \"most frequent\" questions; it returns 0 for missing keys and has `most_common`. `defaultdict` for grouping, like `defaultdict(list)`, so I do not have to check whether a key exists. `deque` whenever I add or remove at both ends: queues, BFS, sliding windows, or a bounded history with `maxlen`. Removing from the front of a list is O(n), but it is O(1) for a deque.\n"
     )},
    {"id": "heapq-k-largest", "question": "How does `heapq` work, and how do you get the k largest elements efficiently?",
     "answer": (
         "`heapq` implements a binary min-heap on top of a plain list: the smallest item is always at index 0, and push and pop are O(log n). For the k largest of n items I keep a min-heap of size k: for each new item, if it is larger than the heap's minimum, I replace the minimum. That is O(n log k) time and O(k) memory, better than sorting, O(n log n), when k is much smaller than n, and it works on a stream. For a max-heap I push negated values.\n"
     )},
    {"id": "stable-sort", "question": "Python's sort is stable. What does that mean, and why does it matter?",
     "answer": (
         "Stable means that items with equal keys keep their original relative order. It allows multi-key sorting in several passes: sort by the secondary key first, then by the primary key. And it is why `reverse=True` is not the same as negating a key: `reverse=True` flips the order of all criteria, including the tie-breaker. For \"count descending, then word ascending\" I use the key `(-count, word)`.\n"
     )},
    {"id": "closures-late-binding", "question": "What is a closure? Explain the late-binding pitfall.",
     "answer": (
         "A closure is an inner function that remembers variables from the enclosing function's scope, even after that function has returned. It captures the variable, not its current value. So lambdas created in a loop, `[lambda: i for i in range(3)]`, all see the final value of `i` when they are called and return 2. The fix is to bind the current value, with a default argument `lambda i=i: i` or with `functools.partial`. To assign to the captured variable you need `nonlocal`.\n"
     )},
    {"id": "decorators-wraps", "question": "What is a decorator? Why use `functools.wraps`?",
     "answer": (
         "A decorator is a function that takes a function and returns a new function, usually a wrapper that adds behaviour before or after the call: logging, timing, caching, retries, access checks. `@deco` above a definition means `f = deco(f)`. The wrapper takes `*args, **kwargs` so it works for any signature. `functools.wraps` copies the original name, docstring and other metadata onto the wrapper; without it, tracebacks, logs and tools like pytest see a function called \"wrapper\".\n"
     )},
    {"id": "lru-cache", "question": "What does `lru_cache` do, and what are its limits?",
     "answer": (
         "It memoizes a function: results are stored in a dictionary keyed by the arguments, so repeated calls with the same arguments return instantly. It turns exponential recursive solutions, like naive Fibonacci or counting grid paths, into polynomial ones. Its limits: the arguments must be hashable, the cache uses memory (`maxsize` bounds it, with least-recently-used eviction), and the function should be pure. Caching a function that reads a file or depends on global state can return stale results.\n"
     )},
    {"id": "context-managers", "question": "How do you write a context manager, and when do you need one?",
     "answer": (
         "Whenever setup must be paired with a guaranteed cleanup: closing files, releasing locks, restoring a setting, or writing a file atomically. The easiest way is `@contextlib.contextmanager` on a generator: the code before `yield` is the setup, and the code after it, inside a `finally`, is the cleanup, so it also runs when the block raises. A class with `__enter__` and `__exit__` does the same.\n"
     )},
    {"id": "type-hints", "question": "Are type hints checked at run time? Why use them then?",
     "answer": (
         "No. Python stores them in `__annotations__` but does not enforce them; passing a string where an `int` is annotated still runs. They are for humans and tools: they document the interface, let the editor autocomplete and flag mistakes, and let a static checker such as mypy or pyright catch bugs before running. For run-time validation you need explicit checks or a library such as pydantic.\n"
     )},
    {"id": "groupby", "question": "When would you use `itertools.groupby`, and what is its catch?",
     "answer": (
         "`groupby` groups consecutive items with the same key; it is lazy and constant-memory. The catch is \"consecutive\": equal keys separated by other items form separate groups. So to group a whole dataset by key I either sort by that key first, which costs O(n log n), or use a `defaultdict(list)`, which is O(n) but keeps everything in memory. `groupby` is exactly right for run-length encoding or for streams that are already sorted.\n"
     )},
]

WRITE = []
