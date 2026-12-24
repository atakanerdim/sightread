# sightread

**Sight-reading practice for Python.** Predict what code does, prove where it breaks, write tests that catch every bug. Real Python runs in your browser and judges every answer.

**[Open sightread](https://atakanerdim.github.io/sightread/)** &nbsp; [![verify](https://github.com/atakanerdim/sightread/actions/workflows/verify.yml/badge.svg)](https://github.com/atakanerdim/sightread/actions/workflows/verify.yml)

<p>
  <img src=".github/assets/home.png" width="250" alt="Title page: sightread, with its decks listed as Op. 1 and Op. 2">
  <img src=".github/assets/hunt.png" width="250" alt="A hunt exercise: an experiment catches the bug and the difference is revealed">
  <img src=".github/assets/predict-dark.png" width="250" alt="A predict exercise in the dark theme">
</p>

## Why

When machines write most of the code, the scarce skill is reading it: knowing what a snippet will do before it runs, noticing where an implementation drifts from its specification, and proving it. Musicians train the same reflex with sight-reading, playing a page correctly the first time they see it. sightread is that practice, with Python on the stand.

## Five kinds of exercise

**Predict.** A short snippet, and one question: what does `result` hold after it runs? You type a Python value, not a multiple-choice letter. `2` and `2.0` are different answers.

```python
a = [1, 2]
b = a
b += [3]
result = a
```

**Hunt.** A function that almost matches its docstring. You do not get to point at a line and guess. You write an experiment, and the bug is yours only when the buggy version and the correct one disagree on it.

```python
def rotate(items: list, k: int) -> list:
    """Return a new list rotated to the RIGHT by k positions.
    rotate([1, 2, 3], 7) == [3, 1, 2]    # k larger than len wraps
    """
    if not items:
        return []
    return items[-k:] + items[:-k] if k else items[:]
```

**Verify.** A specification and a set of hidden buggy implementations. You write plain `assert` lines. They have to pass on the correct code and fail on every buggy version; the page tells you how many you caught, not which lines to add.

**Explain.** A question a reviewer or an interviewer would ask. You answer first, in your own words, then hold your answer against a model answer and mark yourself.

**Write.** The small core worth writing from a blank page. Hidden checks run against your code and tell you, by name, which ones fail.

## There is no answer key

Nothing in sightread is correct because somebody wrote it down.

- The page loads CPython compiled to WebAssembly ([Pyodide](https://pyodide.org)) and runs every snippet, experiment and test.
- A hunt is decided by running your experiment on the reference and on the buggy version and comparing the outcomes: value, type, exception, printed output.
- An experiment that gives a different outcome each time it runs (randomness, clocks) is refused rather than counted as proof. Memory addresses are ignored. An endless loop is stopped by a line budget and counts as an outcome.
- Every buggy version is a mutant: a small edit to a reference solution, the kind of slip a person or a model makes.
- What you write is judged by hidden checks that the reference solution passes and every mutant fails.

Explain is the one exception: a model answer is prose, and you are the judge. Even there, every code example inside a model answer is executed before it ships.

The decks themselves are held to the same standard. `tools/verify.py` runs 924 checks: every predict item must accept its expected value and reject a wrong one, every mutant must be caught by a known experiment that stays quiet on the reference, every verify item must have tests that kill each buggy version on their own, and the hidden checks of every write item must pass on the reference and fail on each mutant. The checks run twice on every push, under CPython and under the Pyodide build the browser uses.

## What is in the decks

<!-- decks -->
| | Deck | Predict | Hunt | Verify | Explain | Write | Covers |
|---|---|---|---|---|---|---|---|
| Op. 1 | *Python core* | 22 | 22 | 2 | 14 | 2 | numbers and floats, names and objects, copies, slicing, dictionaries and sets, loops, default arguments, scope, exceptions, files, the standard library |
| Op. 2 | *Idiomatic Python* | 24 | 32 |  | 12 |  | comprehensions, generators, Counter and defaultdict, heapq, bisect and deque, sorting, functools and itertools, closures and decorators, context managers, type hints, unpacking and match |
| Op. 3 | *Objects and classes* | 16 | 33 | 1 | 12 | 1 | class and instance attributes, special methods, properties, dataclasses, inheritance and abstract classes, a data loader, command-line configuration and logging, a replay buffer, an LRU cache |
| Op. 4 | *Algorithms and complexity* | 12 | 25 |  | 10 |  | counting steps and growth, hash maps and two pointers, sliding windows, stacks, graph search and topological order, heaps, binary search, dynamic programming, a function to debug |
| Op. 5 | *NumPy* | 22 | 30 | 1 | 12 | 1 | views and copies, dtypes, indexing, broadcasting, reductions, linear algebra, random generators, vectorization, numerical stability, regression, k-means, PCA and k-NN, softmax and cross-entropy |
<!-- /decks -->

New exercises come from one deck at a time, the one you pick on the title page. Reviews come from everything you have seen.

Exercises you miss come back soon; the ones you get right come back later, and later again. The page arranges that for you and never shows a clock or a calendar.

## The agent track

The five skills are the parts of one job: getting correct code out of a coding agent. [AGENT_TRACK.md](AGENT_TRACK.md) puts them in working order: write the brief, write the tests before reading the code, predict, hunt, explain, and keep the brief and the tests. It also shows how to practise that on the decks, and how to turn generated code that fooled you into an exercise.

## Your progress is yours

There is no account and no tracking, and nothing you type leaves the page. Progress lives in your browser's local storage. You can save it to a file and load it on another device.

The page talks to one outside host, the CDN that serves Pyodide. Fonts are served from this repository.

## Run it yourself

The site is plain files, with no build step for the page:

```sh
python -m http.server --directory docs
```

Rebuild and verify every deck:

```sh
python tools/build_deck.py
python tools/verify.py
npm install --no-save pyodide@0.29.5 && node tools/verify_pyodide.cjs
```

`tools/browser_test.py` drives the whole flow in a real browser at phone size.

## Add an exercise

A deck is a folder under `content/`, listed in `content/decks.json`: specifications in `exercises/`, solutions in `reference/`, and a `deck.py` that lists predict snippets, mutants (as edits to the reference) with one proving experiment each, questions with model answers, and hidden checks for the exercises to write. [CONTRIBUTING.md](CONTRIBUTING.md) walks through it. The verifier will tell you if your mutant cannot be caught, or if your experiment catches the reference too.

## What is not a deck

Some Python does not belong on a phone. Data work with pandas and scikit-learn, and anything that trains a model, is about files, environments and runs. That is learned on your own computer, in a repository with a test suite, and the decks stop where it begins. The [agent track](AGENT_TRACK.md) is the bridge: the same brief, tests, prediction and hunt, applied to that work.

## Credits

Python in the browser is [Pyodide](https://pyodide.org). The typefaces are Old Standard TT, Instrument Sans and Commit Mono, each under the SIL Open Font License ([details](docs/fonts/README.md)). The code and the exercises are MIT licensed.

Built with Claude; every exercise in the decks is verified by running it.
