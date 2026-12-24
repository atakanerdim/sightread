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
         "assert main([\"yok.txt\"]) == 1\n"
         "assert main([\"yok.txt\", \"0\"]) == 2\n"
     ),
     "kills": {"case-sensitive": "assert compute_stats(\"The the\")[\"unique\"] == 1\n", "no-tiebreak": "assert compute_stats(\"b a\")[\"top\"] == [(\"a\", 1), (\"b\", 1)]\n", "split-newline": "assert compute_stats(\"\")[\"lines\"] == 0\n", "missing-file-ok": "assert main([\"yok.txt\"]) == 1\n", "zero-n-allowed": "assert main([\"yok.txt\", \"0\"]) == 2\n"}},
]
