# The agent track

The five skills on the site are not five subjects. They are the five parts of one job: getting correct code out of a coding agent. This page puts them in the order you use them on real work.

The rule behind all of it: **the brief and the tests are yours; the code is replaceable.** If you can state what the code must do and prove whether it does, it matters much less who typed it.

## The loop

**1. Brief.** Write the task the way an exercise file states it: a signature, a docstring, two or three examples, the edge cases, and what must not happen (the input must not change, the global random state must not be touched, no sorting because it has to be O(n)). A brief is good enough when two different programs that satisfy it would both be acceptable to you. If one of them would not be, the missing sentence belongs in the brief.

**2. Tests before code.** Write your asserts from the brief alone, before you look at what the agent produced. This is the Verify skill. Cover the example from the brief, the boundaries (empty, one element, duplicates, ties), one invariant (the input is unchanged, the same seed gives the same result) and one error case. Tests written after reading the code tend to describe the code. Tests written before describe the task.

**3. Predict, then run.** Pick two inputs, read the agent's code, and say what it returns. Then run it. This is the Predict skill. A wrong prediction means one of two things: the code is wrong, or you do not understand it yet. Neither is a state in which to merge.

**4. Hunt.** Try to break it on purpose. The decks are a catalogue of how plausible code goes wrong, so use them as a checklist:

- boundaries: off by one, strict against non-strict comparison, the empty input
- shared state: mutable default arguments, class attributes, input modified in place
- order: ties, stability, "first one wins" against "last one wins"
- silence: a broadcast that should have been an error, a key that was read and thereby created, an exception that was swallowed
- numbers: overflow, cancellation, float32 accumulation, integer against true division
- global state: the random module, logging handlers, caches
- cost: the same answers in the wrong complexity class, which no assert on values will ever show

**5. Explain.** Write two sentences: why the code is correct, and what it costs in time and memory. This is the Explain skill. If the two sentences will not come, the review is not finished.

**6. Keep.** The brief and the tests go into the repository next to the code. Next time the code is regenerated, they are what makes that safe.

## Practice on the decks

**Brief an agent, let the hidden checks judge.** Open a Write exercise. Give an agent the specification and nothing else, then paste its answer into the box. The checks are named, so a failure tells you which sentence of the specification was missed. Decide each time whether the agent ignored the sentence or the sentence was not clear enough to be followed.

**Race an agent at Verify.** Open a Verify exercise with hidden versions and write your asserts. Then ask an agent for tests from the same specification and run those. Compare which buggy versions each set leaves alive. The interesting cases are the versions only one of you caught.

**Turn a real miss into an exercise.** When generated code fools you in your own work, reduce it to one function and one experiment that shows the bug. That is exactly the shape of a Hunt item: a reference, an edit, and a witness. [CONTRIBUTING.md](CONTRIBUTING.md) shows where it goes, and `tools/verify.py` will tell you whether your experiment really separates the two versions. A deck built from your own near misses trains the reading you actually need.

**Find the bug that has no witness.** Some mutants in the decks are marked `"hunt": False` with a note: the same answers, only slower, or different only in a warning. Read a few in `content/*/deck.py`. They are the reminder that tests on values do not cover cost, and that part of a review can only be done by reading.

## Reviewing a change an agent made

Before you accept it, you should be able to answer yes to each line.

- Is there a brief, and would I accept any program that satisfies it?
- Did I write at least one test before reading the code, and did I see it fail on a wrong version?
- Did I predict the result for two inputs and get both right?
- Did I go through the hunt list above, not only the happy path?
- Can I state the complexity, and is it the one the task needs?
- Are the brief and the tests stored with the code?
