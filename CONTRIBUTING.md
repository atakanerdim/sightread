# Adding to a deck

Everything in a deck is checked by running it, so a contribution is finished when `tools/verify.py` passes, not when it reads well.

## Layout

```
content/<deck>/
  deck.py            what the deck contains (see below)
  exercises/x.py     the specification: signatures and docstrings, bodies raise NotImplementedError
  reference/x.py     a correct solution
docs/decks/<deck>.json   built from the above; commit it together with your change
content/decks.json       the decks, in the order the title page lists them
```

A deck that needs a library Pyodide ships (NumPy, for example) names it in `deck.py` as `PACKAGES = ["numpy"]`. The page fetches it the first time an exercise of that deck is opened.

## A predict item

Add an entry to `PREDICT` in `deck.py`:

```python
{"id": "dict-get", "topic": "dictionaries", "expect": "1",
 "code": (
     "d = {\"a\": 1}\n"
     "result = d.get(\"b\", 0) + len(d)\n"
 ),
 "why": "`get` returns the default without inserting the key, so `len(d)` stays 1."},
```

The snippet must end with a variable named `result`. `expect` is a Python literal, or the name of the exception the snippet raises. It is used only by the verifier and never shipped to the page. `why` is one or two sentences about the idea, shown after the reader answers.

## A mutant (a hunt item)

A mutant is a list of `(old, new)` edits applied to the reference file. Each `old` string must occur exactly once in the reference.

```python
{"id": "no-modulo",
 "edits": [("    k = k % len(items)          # handles k > len and negative k\n", "")],
 "witness": "rotate([1, 2, 3], 7)\n"},
```

`witness` is an experiment on which the mutant and the reference disagree. It is revealed only when a reader gives up. Good mutants are the slips people and models really make: a missing boundary, a shared default, a shallow copy. A bug that changes speed but not behaviour cannot be hunted; mark it `"hunt": False`.

## A verify item

Add an entry to `VERIFY` with `model_tests` (asserts that pass on the reference and kill every version) and `kills` (for each version, a test that kills that version and no other). The second list is what keeps two versions from being the same bug twice.

## An explain item

Add an entry to `EXPLAIN`: a `question` and a model `answer` of a few sentences. A fenced block in the answer that starts with `>>>` is run as a doctest, so an example cannot drift from what Python does.

## A write item

Add an entry to `WRITE`: a `starter`, an optional `prelude` of helpers, and `checks`, a list of `(name, assert lines)`. The name is what the reader sees when a check fails, so make it a sentence of the specification. `against` names a verify item: the reference must pass every check, and each buggy version of that item must fail at least one.

## Check your work

```sh
python tools/build_deck.py
python tools/verify.py
```

The verifier fails with the item's id if an expected value is wrong, a witness does not catch its mutant, a witness also "catches" the reference, or a version survives the model tests.

## Style

- Problem text, code and comments are in English.
- No time limits and no durations, in exercises or in the interface.
- No personal data, in content or in examples.
