"""Verify a built deck and the engine with positive and negative controls.

    python tools/verify.py core

Nothing in a deck is trusted because someone wrote it down: every predict item
must accept its expected value and reject a wrong one, every witness must tell
its mutant from the reference (and must not tell the reference from itself),
and every verify item must have model tests that kill each buggy version on
their own. The same checks run under CPython and under Pyodide.
"""

import base64
import doctest
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def text(encoded):
    return base64.b64decode(encoded).decode("utf-8")


def check(engine, built, deck):
    failures, tally = [], {}

    def call(name, **args):
        return json.loads(engine.call(name, json.dumps(args)))

    def record(group, ok, what):
        tally.setdefault(group, [0, 0])
        tally[group][1] += 1
        tally[group][0] += bool(ok)
        if not ok:
            failures.append(f"{group}: {what}")

    items = built["items"]
    expect = {e["id"]: e["expect"] for e in deck.PREDICT}
    for item in (i for i in items if i["kind"] == "predict"):
        right = expect[item["id"].rsplit("/", 1)[1]]
        r = call("predict", code=item["code"], text=right)
        record("predict accepts the expected value", r["status"] == "correct", f"{item['id']} {r}")
        r = call("predict", code=item["code"], text="'__wrong__'")
        record("predict rejects a wrong value", r["status"] == "wrong" and not r["near"], f"{item['id']} {r}")
        if right.lstrip("-").replace(".", "", 1).isdigit():
            neighbour = str(int(float(right))) if "." in right else right + ".0"
            r = call("predict", code=item["code"], text=neighbour)
            record("predict tells int from float", r["status"] == "wrong" and r["near"], f"{item['id']} {neighbour} {r}")
    for junk in ["", "abc def", "import os"]:
        r = call("predict", code="result = 1", text=junk)
        record("predict refuses unreadable input", r["status"] == "unreadable", f"{junk!r} {r}")

    hunts = [i for i in items if i["kind"] == "hunt"]
    for round_no in (1, 2):          # twice: a run must not leave files or state behind for the next
        for item in hunts:
            reference, mutant, witness = text(item["reference"]), text(item["mutant"]), text(item["witness"])
            r = call("compare", reference=reference, mutant=mutant, cell=witness)
            record(f"witness catches its mutant (round {round_no})", r["status"] == "caught", f"{item['id']} {r}")
            r = call("compare", reference=reference, mutant=reference, cell=witness)
            record(f"witness is quiet on the reference (round {round_no})", r["status"] == "same", f"{item['id']} {r}")
    probe = "def digit_sum(n):\n    return sum(int(c) for c in str(abs(n)))\n"
    cases = [("import random\nrandom.random()", "flaky"), ("import time\ntime.perf_counter()", "flaky"), ("x = 1", "empty"),
             ("def (", "syntax"), ("while True:\n    pass", "timeout"), ("object()", "same"), ("digit_sum", "same"),
             ("print(digit_sum)", "same"), ("print('hello')", "same")]
    for cell, wanted in cases:
        r = call("compare", reference=probe, mutant=probe.replace("abs(n)", "n"), cell=cell)
        record("engine statuses", r["status"] == wanted, f"{cell!r}: wanted {wanted}, got {r['status']}")
    r = call("compare", reference="def f(n):\n    return n\n", mutant="def f(n):\n    while True:\n        pass\n", cell="f(1)")
    record("engine statuses", r["status"] == "caught" and r["mutant"]["kind"] == "timeout", f"endless mutant {r}")

    models = {v["id"]: v for v in deck.VERIFY}
    for item in (i for i in items if i["kind"] == "verify"):
        model = models[item["id"].rsplit("/", 1)[1]]
        reference = text(item["reference"])
        versions = {k: text(v) for k, v in item["versions"].items()}
        r = call("run_tests", reference=reference, versions=versions, tests=model["model_tests"])
        record("model tests kill every version", r["status"] == "ok" and r["survived"] == [], f"{item['id']} {r}")
        r = call("run_tests", reference=reference, versions=versions, tests="assert True\n")
        record("a trivial test kills nothing", r["status"] == "ok" and r["killed"] == [], f"{item['id']} {r}")
        assert set(model["kills"]) == set(versions), f"{item['id']}: `kills` must name every version"
        for version, tests in model["kills"].items():
            r = call("run_tests", reference=reference, versions=versions, tests=tests)
            record("a targeted test kills only its version", r["status"] == "ok" and r["killed"] == [version], f"{item['id']}/{version} {r}")
        for tests, wanted in [("assert 1 == 2\n", "reference_failed"), ("x = 1\n", "no_assert"), ("assert (\n", "syntax")]:
            r = call("run_tests", reference=reference, versions=versions, tests=tests)
            record("verify statuses", r["status"] == wanted, f"{item['id']} {tests!r}: got {r['status']}")

    for item in (i for i in items if i["kind"] == "explain"):
        for block in re.findall(r"```(?:python)?\n(.*?)```", item["answer"], re.S):
            if not block.lstrip().startswith(">>>"):
                continue
            test = doctest.DocTestParser().get_doctest(block, {}, item["id"], None, 0)
            runner = doctest.DocTestRunner(verbose=False)
            runner.run(test, out=lambda text: None)
            record("examples in model answers run as written", runner.tries > 0 and runner.failures == 0,
                   f"{item['id']}: {runner.failures} of {runner.tries} failed")

    by_id = {i["id"]: i for i in items}
    for item in (i for i in items if i["kind"] == "write"):
        checks = [[c["name"], text(c["code"])] for c in item["checks"]]
        r = call("write", solution=text(item["reference"]), checks=checks, prelude=item["prelude"])
        failed = [x["name"] for x in r.get("results", []) if not x["passed"]]
        record("the reference passes every hidden check", r["status"] == "ok" and r["passed"] == r["total"], f"{item['id']} {failed or r}")
        r = call("write", solution=item["starter"], checks=checks, prelude=item["prelude"])
        record("the starter code does not pass", r["status"] != "ok" or r["passed"] < r["total"], f"{item['id']} {r['status']}")
        for version, source in by_id[item["against"]]["versions"].items():
            r = call("write", solution=text(source), checks=checks, prelude=item["prelude"])
            record("the hidden checks fail on every buggy version", r["status"] == "ok" and r["passed"] < r["total"], f"{item['id']}/{version} {r['status']}")
        r = call("write", solution="def (", checks=checks, prelude=item["prelude"])
        record("write statuses", r["status"] == "syntax", f"{item['id']} {r['status']}")
        r = call("write", solution="raise RuntimeError('boom')\n", checks=checks, prelude=item["prelude"])
        record("write statuses", r["status"] == "crashed", f"{item['id']} {r['status']}")

    return {"identity": call("identity"), "deck": built["version"], "counts": built["counts"],
            "checks": {k: f"{v[0]}/{v[1]}" for k, v in sorted(tally.items())},
            "passed": sum(v[0] for v in tally.values()), "total": sum(v[1] for v in tally.values()),
            "failures": failures, "ok": not failures}


def main(name="core", root=ROOT):
    root = pathlib.Path(root)
    engine = _load(root / "docs" / "engine.py", "engine")
    deck = _load(root / "content" / name / "deck.py", f"deck_{name}")
    raw = (root / "docs" / "decks" / f"{name}.json").read_text(encoding="utf-8")
    summary = check(engine, json.loads(raw), deck)
    summary["deck_sha256"] = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return summary


def everything(root=ROOT):
    """Verify every deck in content/decks.json. Returns one summary per deck."""
    names = json.loads((pathlib.Path(root) / "content" / "decks.json").read_text(encoding="utf-8"))
    return [main(name, root) for name in names]


if __name__ == "__main__":
    results = [main(sys.argv[1])] if len(sys.argv) > 1 else everything()
    for result in results:
        print(json.dumps(result if len(results) == 1 else {k: result[k] for k in ("deck", "counts", "passed", "total", "failures", "ok")},
                         ensure_ascii=False, indent=1))
    print(f"{sum(r['passed'] for r in results)} of {sum(r['total'] for r in results)} checks passed "
          f"on {results[0]['identity']['python']}", file=sys.stderr)
    sys.exit(0 if all(r["ok"] for r in results) else 1)
