"""Deck: Python core.

Every entry here is checked by tools/verify.py: a predict item needs `expect`,
a mutant needs a `witness` (an experiment that tells it from the reference),
and a verify item needs model tests that kill every buggy version.
"""

TITLE = "Python core"

# Predict: what does `result` hold after the snippet runs? `expect` is only used by the verifier.
PREDICT = [
    {"id": "floor-division", "topic": "floor division", "expect": "-4",
     "code": "result = 7 // -2\n",
     "why": "`//` rounds toward negative infinity, not toward zero: -3.5 becomes -4."},
    {"id": "modulo-sign", "topic": "modulo", "expect": "2",
     "code": "result = -7 % 3\n",
     "why": "The result of `%` takes the sign of the divisor: -7 == 3 * (-3) + 2."},
    {"id": "float-equality", "topic": "floats", "expect": "False",
     "code": "result = 0.1 + 0.2 == 0.3\n",
     "why": "0.1 and 0.2 have no exact binary representation; their sum is 0.30000000000000004. Compare floats with math.isclose."},
    {"id": "round-half-even", "topic": "rounding", "expect": "6",
     "code": "result = round(2.5) + round(3.5)\n",
     "why": "`round` sends ties to the nearest even number: 2.5 becomes 2 and 3.5 becomes 4."},
    {"id": "true-division", "topic": "division", "expect": "2.0",
     "code": "result = 10 / 5\n",
     "why": "`/` always returns a float. Use `//` when you want an int."},
    {"id": "augmented-assign-list", "topic": "names and objects", "expect": "[1, 2, 3]",
     "code": (
         "a = [1, 2]\n"
         "b = a\n"
         "b += [3]\n"
         "result = a\n"
     ),
     "why": "`b += [3]` extends the list in place, and `a` and `b` are two names for that one list."},
    {"id": "rebind-list", "topic": "names and objects", "expect": "[1, 2]",
     "code": (
         "a = [1, 2]\n"
         "b = a\n"
         "b = b + [3]\n"
         "result = a\n"
     ),
     "why": "`b + [3]` builds a new list and rebinds `b` to it; `a` still names the old one."},
    {"id": "augmented-assign-tuple", "topic": "immutability", "expect": "(1, 2)",
     "code": (
         "t = (1, 2)\n"
         "u = t\n"
         "u += (3,)\n"
         "result = t\n"
     ),
     "why": "Tuples are immutable, so `u += (3,)` builds a new tuple and rebinds `u`; `t` is untouched."},
    {"id": "nested-repeat", "topic": "copies", "expect": "[[1, 0], [1, 0]]",
     "code": (
         "grid = [[0] * 2] * 2\n"
         "grid[0][0] = 1\n"
         "result = grid\n"
     ),
     "why": "The outer `* 2` repeats the same row object. There is one row, visible in two places."},
    {"id": "shallow-copy", "topic": "copies", "expect": "[[1, 9], [2]]",
     "code": (
         "a = [[1], [2]]\n"
         "b = a.copy()\n"
         "b[0].append(9)\n"
         "b.append([3])\n"
         "result = a\n"
     ),
     "why": "`copy()` is shallow: the outer list is new (the append does not reach `a`), the inner lists are shared (`b[0].append(9)` does)."},
    {"id": "str-immutable", "topic": "immutability", "expect": "TypeError",
     "code": (
         "s = \"abc\"\n"
         "s[0] = \"z\"\n"
         "result = s\n"
     ),
     "why": "Strings are immutable; item assignment raises TypeError."},
    {"id": "paren-not-tuple", "topic": "tuples", "expect": "'int'",
     "code": (
         "x = (5)\n"
         "result = type(x).__name__\n"
     ),
     "why": "Parentheses alone do not make a tuple. The comma does: `(5,)`."},
    {"id": "slice-step", "topic": "slicing", "expect": "[1, 3]",
     "code": (
         "nums = [0, 1, 2, 3, 4, 5]\n"
         "result = nums[1:5:2]\n"
     ),
     "why": "Start at index 1, stop before 5, step 2: indexes 1 and 3."},
    {"id": "reverse-slice", "topic": "slicing", "expect": "[5, 4]",
     "code": (
         "nums = [0, 1, 2, 3, 4, 5]\n"
         "result = nums[::-1][:2]\n"
     ),
     "why": "`[::-1]` returns a reversed copy; its first two items are 5 and 4."},
    {"id": "dict-get", "topic": "dictionaries", "expect": "1",
     "code": (
         "d = {\"a\": 1}\n"
         "result = d.get(\"b\", 0) + len(d)\n"
     ),
     "why": "`get` returns the default without inserting the key, so `len(d)` stays 1."},
    {"id": "unhashable-key", "topic": "dictionaries", "expect": "TypeError",
     "code": (
         "d = {}\n"
         "d[[1, 2]] = 3\n"
         "result = d\n"
     ),
     "why": "Dictionary keys must be hashable. A list is mutable and unhashable; use a tuple."},
    {"id": "mutable-default", "topic": "default arguments", "expect": "[1, 2]",
     "code": (
         "def add(x, acc=[]):\n"
         "    acc.append(x)\n"
         "    return acc\n"
         "\n"
         "add(1)\n"
         "result = add(2)\n"
     ),
     "why": "A default value is created once, when `def` runs. Every call shares the same list."},
    {"id": "local-scope", "topic": "scope", "expect": "10",
     "code": (
         "x = 10\n"
         "\n"
         "def g():\n"
         "    x = 5\n"
         "    return x\n"
         "\n"
         "g()\n"
         "result = x\n"
     ),
     "why": "Assignment inside `g` creates a local `x`; the global `x` is untouched."},
    {"id": "equality-identity", "topic": "equality and identity", "expect": "(True, False)",
     "code": (
         "a = []\n"
         "b = []\n"
         "result = (a == b, a is b)\n"
     ),
     "why": "`==` compares contents, `is` compares identity: two separate empty lists are equal but not the same object."},
    {"id": "truthiness-str", "topic": "truthiness", "expect": "True",
     "code": "result = bool(\"False\")\n",
     "why": "Any non-empty string is truthy, whatever it says. Only the empty string is falsy."},
    {"id": "try-finally", "topic": "try / finally", "expect": "['try', 'finally']",
     "code": (
         "log = []\n"
         "\n"
         "def h():\n"
         "    try:\n"
         "        log.append(\"try\")\n"
         "        return 1\n"
         "    finally:\n"
         "        log.append(\"finally\")\n"
         "\n"
         "h()\n"
         "result = log\n"
     ),
     "why": "`finally` runs after `return` is evaluated, just before the function actually returns."},
    {"id": "int-of-float-str", "topic": "type conversion", "expect": "ValueError",
     "code": "result = int(\"3.0\")\n",
     "why": "`int()` only parses integer literals from text; '3.0' needs `float` first."},
]

# Exercises: `exercises/<file>` holds the specification (docstrings), `reference/<file>` the solution.
# A mutant is a list of (old, new) edits applied to the reference; each `old` must occur exactly once.
EXERCISES = [
    {"id": "numbers-text", "file": "numbers_text.py", "title": "Numbers and text",
     "mutants": [
         {"id": "no-abs",
          "edits": [("    n = abs(n)\n", "")],
          "witness": "digit_sum(-12)\n"},
         {"id": "no-lower",
          "edits": [("ch.lower() for ch", "ch for ch")],
          "witness": "is_palindrome(\"Aba\")\n"},
         {"id": "strict-bound",
          "edits": [("if not 0 <= correct <= total:", "if not 0 <= correct < total:")],
          "witness": "format_score(\"ada\", 3, 3)\n"},
     ]},
    {"id": "copies", "file": "copies.py", "title": "Names, objects and copies",
     "mutants": [
         {"id": "shared-row",
          "edits": [("        grid.append([fill] * cols)   # a new row object on every iteration\n", "        grid.append(row)\n"), ("    grid = []\n", (
                  "    grid = []\n"
                  "    row = [fill] * cols\n"
              ))],
          "witness": (
              "g = make_grid(2, 2)\n"
              "g[0][0] = 1\n"
              "g\n"
          )},
         {"id": "shallow-copy",
          "edits": [("    tags = list(record.get(\"tags\", []))        # copy the inner list too\n", "    tags = new.setdefault(\"tags\", [])\n")],
          "witness": (
              "r = {\"tags\": [\"a\"]}\n"
              "with_tag(r, \"b\")\n"
              "r\n"
          )},
         {"id": "in-place",
          "edits": [((
                  "    result = []\n"
                  "    for v in values:\n"
                  "        result.append(v / total)\n"
                  "    return result"
              ), (
                  "    for i in range(len(values)):\n"
                  "        values[i] = values[i] / total\n"
                  "    return values"
              ))],
          "witness": (
              "v = [1.0, 3.0]\n"
              "normalized(v)\n"
              "v\n"
          )},
     ]},
    {"id": "lists", "file": "lists.py", "title": "Lists and slicing",
     "mutants": [
         {"id": "no-modulo",
          "edits": [("    k = k % len(items)          # handles k > len and negative k\n", "")],
          "witness": "rotate([1, 2, 3], 7)\n"},
         {"id": "counts-duplicates",
          "edits": [("        elif x != first and (second is None or x > second):", "        elif second is None or x > second:")],
          "witness": "second_largest([5, 5, 4])\n"},
     ]},
    {"id": "dicts-sets", "file": "dicts_sets.py", "title": "Dictionaries and sets",
     "mutants": [
         {"id": "list-seen",
          "edits": [("    seen = set()", "    seen = []"), ("        seen.add(item)", "        seen.append(item)")],
          "hunt": False, "note": "Performance bug: same behaviour, O(n^2). An experiment cannot show it."},
         {"id": "keeps-punctuation",
          "edits": [("raw.lower().strip(string.punctuation)", "raw.lower()")],
          "witness": "word_counts(\"Hi, hi!\")\n"},
         {"id": "unsorted",
          "edits": [("        result[value] = sorted(result[value])\n", "        pass\n")],
          "witness": "invert({\"b\": 1, \"a\": 1})\n"},
     ]},
    {"id": "loops", "file": "loops.py", "title": "Loops",
     "mutants": [
         {"id": "plain-zip",
          "edits": [("zip(names, scores, strict=True)", "zip(names, scores)")],
          "witness": "pair_up([\"a\", \"b\"], [1])\n"},
         {"id": "starts-at-zero",
          "edits": [("    current = None\n", "    current = 0\n"), ("        if current is None or x > current:", "        if x > current:")],
          "witness": "running_max([-3, -1])\n"},
         {"id": "counts-equal",
          "edits": [("        if x > threshold:", "        if x >= threshold:")],
          "witness": "first_index_above([1, 2, 3], 2)\n"},
     ]},
    {"id": "functions", "file": "functions.py", "title": "Functions and arguments",
     "mutants": [
         {"id": "shared-default",
          "edits": [((
                  "def append_to(item, target: list | None = None) -> list:\n"
                  "    if target is None:\n"
                  "        target = []\n"
              ), "def append_to(item, target: list = []) -> list:\n")],
          "witness": (
              "append_to(1)\n"
              "append_to(2)\n"
          )},
         {"id": "mutates-input",
          "edits": [((
                  "    merged: dict = {}\n"
                  "    for config in configs:\n"
                  "        merged.update(config)\n"
              ), (
                  "    if not configs:\n"
                  "        return dict(overrides)\n"
                  "    merged = configs[0]\n"
                  "    for config in configs[1:]:\n"
                  "        merged.update(config)\n"
              ))],
          "witness": (
              "a = {\"x\": 1}\n"
              "merge_configs(a, {\"y\": 2})\n"
              "a\n"
          )},
     ]},
    {"id": "errors", "file": "errors.py", "title": "Errors and exceptions",
     "mutants": [
         {"id": "no-chain",
          "edits": [("            raise ConfigError(f\"line {line_no}: {err}\") from err", "            raise ConfigError(f\"line {line_no}: {err}\")")],
          "witness": (
              "try:\n"
              "    load_config([\"a\"])\n"
              "except ConfigError as err:\n"
              "    result = err.__cause__ is None\n"
          )},
         {"id": "float-first",
          "edits": [((
                  "    try:\n"
                  "        return int(text)\n"
                  "    except ValueError:\n"
                  "        pass\n"
              ), "")],
          "witness": "parse_value(\"3\")\n"},
         {"id": "line-from-zero",
          "edits": [("enumerate(lines, start=1)", "enumerate(lines)")],
          "witness": "load_config([\"a\"])\n"},
     ]},
    {"id": "files", "file": "files.py", "title": "Files, CSV and JSON", "uses_files": True,
     "mutants": [
         {"id": "empty-as-zero",
          "edits": [("                if not cell or not numeric[name]:", (
                  "                if not numeric[name]:\n"
                  "                    continue\n"
                  "                if not cell:\n"
                  "                    counts[name] += 1\n"
              ))],
          "witness": (
              "from pathlib import Path\n"
              "p = Path(\"a.csv\")\n"
              "p.write_text(\"x,y\\n2,1\\n,1\\n4,1\\n\")\n"
              "column_means(p)\n"
          )},
         {"id": "no-mkdir",
          "edits": [("    json_path.parent.mkdir(parents=True, exist_ok=True)\n", "")],
          "witness": (
              "from pathlib import Path\n"
              "Path(\"a.csv\").write_text(\"x\\n1\\n\")\n"
              "save_summary(Path(\"a.csv\"), Path(\"yeni/alt/o.json\"))\n"
          )},
     ]},
    {"id": "stdlib", "file": "stdlib.py", "title": "Standard library",
     "mutants": [
         {"id": "global-seed",
          "edits": [("    random.Random(seed).shuffle(copy)", (
                  "    random.seed(seed)\n"
                  "    random.shuffle(copy)"
              ))],
          "witness": (
              "import random\n"
              "random.seed(1)\n"
              "shuffled([1, 2, 3], seed=5)\n"
              "random.random()\n"
          )},
         {"id": "pstdev",
          "edits": [("statistics.stdev(values)", "statistics.pstdev(values)")],
          "witness": "mean_and_stdev([1, 2, 3, 4])\n"},
     ]},
    {"id": "wordstats", "file": "wordstats.py", "title": "A command-line word statistics tool",
     "mutants": [
         {"id": "case-sensitive",
          "edits": [("        word = raw.lower().strip(string.punctuation)", "        word = raw.strip(string.punctuation)")]},
         {"id": "no-tiebreak",
          "edits": [("key=lambda kv: (-kv[1], kv[0])", "key=lambda kv: kv[1], reverse=True")]},
         {"id": "missing-file-ok",
          "edits": [((
                  "        return 1\n"
                  "    stats"
              ), (
                  "        return 0\n"
                  "    stats"
              ))]},
         {"id": "split-newline",
          "edits": [("len(text.splitlines())", "len(text.split(\"\\n\"))")]},
         {"id": "zero-n-allowed",
          "edits": [("        if top <= 0:", "        if top < 0:")]},
     ]},
]

# Verify: the reader writes asserts; they must pass on the reference and fail on every buggy version.
# mode "swap":   the visible code is exercises/<file>; each version is the reference with one function swapped in.
# mode "hidden": only the specification is shown; the versions are the exercise's mutants.
VERIFY = [
    {"id": "ai-review", "mode": "swap", "file": "ai_review.py", "title": "Three helpers an assistant wrote",
     "instructions": "An AI assistant wrote these three helpers. The docstrings are the specification; trust them, not the code. Each function hides one bug. Write assert lines that pass on the correct version and fail on each buggy one.",
     "model_tests": (
         "assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]\n"
         "assert dedupe([3, 1]) == [3, 1]\n"
         "assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]\n"
         "assert window_sums([1, 2, 3], 3) == [6]\n"
         "rows = [[1, 2], [3]]\n"
         "assert scale_rows(rows, 10) == [[10, 20], [30]]\n"
         "assert rows == [[1, 2], [3]]\n"
     ),
     "kills": {"dedupe": (
                   "assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]\n"
                   "assert dedupe([3, 1]) == [3, 1]\n"
               ), "window_sums": "assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]\n", "scale_rows": (
                   "rows = [[1, 2], [3]]\n"
                   "scale_rows(rows, 10)\n"
                   "assert rows == [[1, 2], [3]]\n"
               )}},
    {"id": "wordstats", "mode": "hidden", "exercise": "wordstats", "title": "wordstats: tests from a specification",
     "instructions": "You cannot see the code, only the specification. Write assert lines for compute_stats and main. They must pass on the correct version, and each of the five hidden buggy versions must break at least one of them. If you need a file, use a relative path: every run starts in an empty folder.",
     "model_tests": (
         "assert compute_stats(\"The the\")[\"unique\"] == 1\n"
         "assert compute_stats(\"b a\")[\"top\"] == [(\"a\", 1), (\"b\", 1)]\n"
         "assert compute_stats(\"\")[\"lines\"] == 0\n"
         "assert main([\"missing.txt\"]) == 1\n"
         "assert main([\"missing.txt\", \"0\"]) == 2\n"
     ),
     "kills": {"case-sensitive": "assert compute_stats(\"The the\")[\"unique\"] == 1\n", "no-tiebreak": "assert compute_stats(\"b a\")[\"top\"] == [(\"a\", 1), (\"b\", 1)]\n", "split-newline": "assert compute_stats(\"\")[\"lines\"] == 0\n", "missing-file-ok": "assert main([\"missing.txt\"]) == 1\n", "zero-n-allowed": "assert main([\"missing.txt\", \"0\"]) == 2\n"}},
]

# Explain: the reader answers in their own words, then sees a model answer and marks themselves.
# A fenced block that starts with >>> is run as a doctest by the verifier.
EXPLAIN = [
    {"id": "lists-vs-tuples", "question": "Lists vs. tuples: what is the difference and when do you use each?",
     "answer": (
         "Both are ordered sequences. A list is mutable: you can append, remove, or change elements in place. A tuple is immutable, so it is hashable when its elements are hashable, which means it can be a dictionary key or a set element. I use a list for a collection of similar items that grows or changes, and a tuple for a fixed record whose positions have a meaning, like `(height, width)` or a function returning several values.\n"
     )},
    {"id": "assignment-and-copies", "question": "What happens when you write `b = a` for a list? How do you really copy it?",
     "answer": (
         "Assignment never copies in Python; it binds a second name to the same object. After `b = a`, mutating `b` also changes what `a` shows. `a.copy()`, `list(a)` or `a[:]` make a shallow copy: a new outer list whose elements are the same objects. If the elements are mutable, like inner lists, they are still shared. `copy.deepcopy` copies recursively, at a higher cost.\n"
         "\n"
         "```python\n"
         ">>> a = [[1, 2], [3]]\n"
         ">>> b = a.copy()\n"
         ">>> b[0].append(99)\n"
         ">>> a\n"
         "[[1, 2, 99], [3]]\n"
         "```\n"
     )},
    {"id": "is-vs-equals", "question": "What is the difference between `is` and `==`?",
     "answer": (
         "`==` compares values by calling `__eq__`. `is` compares identity: whether both names refer to the very same object. Use `is` only for singletons such as `None` (`if x is None`), and `==` for everything else. Two equal lists are usually different objects, so `[] == []` is True but two separately created lists are not `is`-identical.\n"
     )},
    {"id": "mutable-default", "question": "Explain the mutable default argument problem.",
     "answer": (
         "Default values are evaluated once, when the `def` statement runs, not on every call. So a default like `acc=[]` is a single list shared by all calls that do not pass `acc`, and it keeps growing. The standard fix is `acc=None` plus `if acc is None: acc = []` inside the function.\n"
         "\n"
         "```python\n"
         ">>> def add(x, acc=[]):\n"
         "...     acc.append(x)\n"
         "...     return acc\n"
         ">>> add(1), add(2)\n"
         "([1, 2], [1, 2])\n"
         "```\n"
     )},
    {"id": "unhashable-keys", "question": "Why can't a list be a dictionary key?",
     "answer": (
         "Dictionary and set lookups use the hash of the key to find a bucket. If a key could change after insertion, its hash would change and the entry could no longer be found. So only hashable objects, whose hash never changes during their lifetime, can be keys. Lists are mutable and therefore unhashable; tuples of hashable items, strings, numbers and frozensets are fine.\n"
     )},
    {"id": "membership-cost", "question": "What is the time complexity of `x in my_list` versus `x in my_set`?",
     "answer": (
         "For a list it is O(n): Python scans the elements one by one. For a set or a dict key it is O(1) on average, because it jumps straight to the hash bucket. In the worst case, when many keys collide, a hash lookup degrades to O(n), but that is rare in practice. So for repeated membership tests I convert the list to a set first.\n"
     )},
    {"id": "dunder-main", "question": "What does `if __name__ == \"__main__\":` do?",
     "answer": (
         "Every module has a `__name__` variable. When a file is run directly, its `__name__` is `\"__main__\"`; when it is imported, `__name__` is the module's name. The guard lets a file be both an importable module and a runnable script: code under the guard, like parsing command-line arguments, runs only when the file is executed directly, not when tests or other modules import it.\n"
     )},
    {"id": "args-kwargs", "question": "`*args` and `**kwargs`: what are they, and what is a keyword-only argument?",
     "answer": (
         "`*args` collects extra positional arguments into a tuple, and `**kwargs` collects extra keyword arguments into a dict. Any parameter that comes after `*args`, or after a bare `*`, is keyword-only: it can only be passed by name. That is useful for options like `precision=2` or `strict=True`, because the call site becomes self-documenting and the order cannot be confused.\n"
     )},
    {"id": "try-except-else-finally", "question": "Explain `try`, `except`, `else` and `finally`.",
     "answer": (
         "The `try` block holds code that may fail. An `except` block runs if a matching exception is raised. `else` runs only if no exception happened, which keeps the `try` block small, so I do not accidentally catch errors from unrelated code. `finally` always runs, with or without an exception and even after a `return`, so it is used for cleanup, although a `with` statement is usually the cleaner way to do cleanup.\n"
     )},
    {"id": "custom-exceptions", "question": "Why define your own exception class?",
     "answer": (
         "A custom exception, like `ConfigError(ValueError)`, lets callers catch exactly the errors of my component and nothing else, and its name documents what went wrong. Subclassing an appropriate built-in, here `ValueError`, keeps it compatible with code that already catches the broader type. When I translate a low-level error, I use `raise NewError(...) from err`, so the original cause stays in the traceback.\n"
     )},
    {"id": "with-statement", "question": "What does the `with` statement guarantee?",
     "answer": (
         "`with` uses a context manager: it calls `__enter__` at the start and guarantees that `__exit__` is called at the end of the block, even if an exception is raised inside it. For files, that means the file is always closed. The same pattern is used for locks, database transactions and, in PyTorch, `torch.no_grad()`.\n"
     )},
    {"id": "float-comparison", "question": "Why is `0.1 + 0.2 != 0.3`, and how do you compare floats?",
     "answer": (
         "Floats are stored in binary, and 0.1 has no exact binary representation, just as 1/3 has no exact decimal one. The small representation errors add up, so the sum is 0.30000000000000004. I compare floats with a tolerance: `math.isclose` in code, `pytest.approx` in tests, `np.allclose` for arrays. For money I would use integers (cents) or the `decimal` module.\n"
         "\n"
         "```python\n"
         ">>> 0.1 + 0.2\n"
         "0.30000000000000004\n"
         ">>> import math\n"
         ">>> math.isclose(0.1 + 0.2, 0.3)\n"
         "True\n"
         "```\n"
     )},
    {"id": "floor-division-and-modulo", "question": "What do `7 // -2` and `-7 % 3` return, and why?",
     "answer": (
         "`7 // -2` is `-4`, because floor division rounds toward minus infinity, not toward zero. `-7 % 3` is `2`, because the result of `%` always has the sign of the divisor, which keeps the identity `a == (a // b) * b + a % b` true. This differs from C and from MATLAB's `rem`, but it matches MATLAB's `mod`.\n"
     )},
    {"id": "reproducible-randomness", "question": "How do you make a random experiment reproducible?",
     "answer": (
         "I seed every source of randomness and avoid hidden global state. Inside a function I prefer a private generator, `random.Random(seed)` or `np.random.default_rng(seed)`, and pass it around, rather than calling `random.seed`, which resets the generator that the whole program shares. In a deep learning project I also seed PyTorch and data-loader workers, and I record the seed together with the results.\n"
     )},
]

# Write: the reader writes the code; hidden checks judge it. Each check is a few assert lines run against
# the reader's module (IMPORT_OUTPUT holds whatever the module printed while loading). `against` names a
# verify item: the checks must also fail on every buggy version listed there.
WRITE = [
    {"id": "wordstats", "title": "Write wordstats from its specification", "file": "wordstats.py", "against": "wordstats",
     "instructions": "Write compute_stats and main so that they meet the specification. The checks stay hidden; you see their names and which ones fail. If you need a file, use a relative path.",
     "spec": "docstring", "starter": (
         "import string\n"
         "import sys\n"
         "from pathlib import Path\n"
         "\n"
         "\n"
         "def compute_stats(text: str, top: int = 3) -> dict:\n"
         "    raise NotImplementedError\n"
         "\n"
         "\n"
         "def main(argv: list[str]) -> int:\n"
         "    raise NotImplementedError\n"
         "\n"
         "\n"
         "if __name__ == \"__main__\":\n"
         "    sys.exit(main(sys.argv[1:]))\n"
     ),
     "prelude": (
         "import contextlib\n"
         "import io\n"
         "from pathlib import Path\n"
         "\n"
         "\n"
         "def run_main(argv):\n"
         "    out, err = io.StringIO(), io.StringIO()\n"
         "    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):\n"
         "        code = main(argv)\n"
         "    return code, out.getvalue(), err.getvalue()\n"
     ),
     "checks": [
         ("the example from the specification", (
              "assert compute_stats(\"The cat. The hat!\\nA cat\") == {\n"
              "    \"lines\": 2, \"words\": 6, \"unique\": 4, \"top\": [(\"cat\", 2), (\"the\", 2), (\"a\", 1)]}\n"
          )),
         ("words are lowercased", "assert compute_stats(\"Tea tea TEA\")[\"top\"] == [(\"tea\", 3)]\n"),
         ("punctuation is stripped from the ends, not from the middle", (
              "stats = compute_stats(\"(hello) don't --- stop!\", top=5)\n"
              "assert stats[\"words\"] == 3 and stats[\"unique\"] == 3\n"
              "assert (\"don't\", 1) in stats[\"top\"] and (\"hello\", 1) in stats[\"top\"]\n"
          )),
         ("ties are broken alphabetically", "assert compute_stats(\"b a c a b c\")[\"top\"] == [(\"a\", 2), (\"b\", 2), (\"c\", 2)]\n"),
         ("top limits the list, and never pads it", (
              "assert compute_stats(\"a a b c\", top=1)[\"top\"] == [(\"a\", 2)]\n"
              "assert len(compute_stats(\"a b\", top=5)[\"top\"]) == 2\n"
          )),
         ("lines are counted the way str.splitlines counts them", (
              "assert compute_stats(\"\")[\"lines\"] == 0\n"
              "assert compute_stats(\"a\\n\")[\"lines\"] == 1\n"
              "assert compute_stats(\"a\\nb\")[\"lines\"] == 2\n"
          )),
         ("an empty text", "assert compute_stats(\"\") == {\"lines\": 0, \"words\": 0, \"unique\": 0, \"top\": []}\n"),
         ("main prints the four lines and returns 0", (
              "Path(\"notes.txt\").write_text(\"The cat. The hat!\\nA cat\", encoding=\"utf-8\")\n"
              "code, out, err = run_main([\"notes.txt\"])\n"
              "assert code == 0\n"
              "assert out.splitlines() == [\"lines: 2\", \"words: 6\", \"unique: 4\", \"top: cat=2, the=2, a=1\"]\n"
          )),
         ("main takes N", (
              "Path(\"f.txt\").write_text(\"x y y z\", encoding=\"utf-8\")\n"
              "code, out, err = run_main([\"f.txt\", \"1\"])\n"
              "assert code == 0 and out.splitlines()[-1] == \"top: y=2\"\n"
          )),
         ("a file with no words prints top: (none)", (
              "Path(\"empty.txt\").write_text(\"\", encoding=\"utf-8\")\n"
              "code, out, err = run_main([\"empty.txt\"])\n"
              "assert code == 0 and out.splitlines()[-1] == \"top: (none)\"\n"
          )),
         ("the file is read as UTF-8", (
              "Path(\"accents.txt\").write_text(\"naïve café naïve\", encoding=\"utf-8\")\n"
              "code, out, err = run_main([\"accents.txt\"])\n"
              "assert out.splitlines()[-1] == \"top: naïve=2, café=1\"\n"
          )),
         ("wrong number of arguments", (
              "for argv in ([], [\"a\", \"1\", \"2\"]):\n"
              "    code, out, err = run_main(argv)\n"
              "    assert code == 2 and err.strip() == \"usage: wordstats PATH [N]\" and out == \"\"\n"
          )),
         ("N must be a positive integer", (
              "Path(\"f.txt\").write_text(\"x\", encoding=\"utf-8\")\n"
              "for n in (\"0\", \"-1\", \"abc\", \"1.5\"):\n"
              "    code, out, err = run_main([\"f.txt\", n])\n"
              "    assert code == 2 and err.strip() == \"error: N must be a positive integer\"\n"
          )),
         ("a missing file", (
              "code, out, err = run_main([\"missing.txt\"])\n"
              "assert code == 1 and err.strip() == \"error: file not found: missing.txt\"\n"
          )),
         ("importing the file prints nothing", "assert IMPORT_OUTPUT == \"\"\n"),
     ]},
    {"id": "ai-review-repair", "title": "Repair the three helpers", "file": "ai_review.py", "against": "ai-review",
     "instructions": "These are the three helpers an assistant wrote. Each has one bug. Fix the code until every check passes; the docstrings are the specification.",
     "spec": "", "starter": "exercise", "prelude": "",
     "checks": [
         ("dedupe keeps first occurrences, in order", "assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]\n"),
         ("every dedupe call is independent", (
              "dedupe([3, 1])\n"
              "assert dedupe([3, 1]) == [3, 1]\n"
          )),
         ("dedupe leaves its input alone", (
              "items = [1, 1]\n"
              "assert dedupe(items) == [1] and items == [1, 1]\n"
          )),
         ("window_sums covers every window", (
              "assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]\n"
              "assert window_sums([1, 2, 3], 3) == [6]\n"
          )),
         ("a window longer than the list gives []", "assert window_sums([1, 2], 3) == []\n"),
         ("scale_rows multiplies every number", "assert scale_rows([[1, 2], [3]], 10) == [[10, 20], [30]]\n"),
         ("scale_rows leaves its input unchanged", (
              "rows = [[1, 2], [3]]\n"
              "scale_rows(rows, 10)\n"
              "assert rows == [[1, 2], [3]]\n"
          )),
     ]},
]
