"""sightread engine: the judge behind every exercise.

There is no answer key anywhere. Each exercise is judged by running code:

- predict:  run a snippet, compare its `result` with the reader's prediction.
- hunt:     run the reader's experiment against the reference and against a
            buggy version; the bug is proven when the two outcomes differ.
- verify:   run the reader's asserts against the reference (must pass) and
            against each buggy version (must fail).
- write:    run hidden checks against the reader's own module.

The same file runs in the browser (Pyodide) and under plain CPython, which is
how the decks are verified in CI. The only public entry point is
`call(name, json_args) -> json`.
"""

import ast
import builtins
import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import traceback

VERSION = "engine-3"
LINE_BUDGET = 300_000     # traced line events allowed per run (stops endless loops)
REPR_LIMIT = 4_000
_ADDRESS = re.compile(r" at 0x[0-9A-Fa-f]+")


class BudgetExceeded(BaseException):
    """Raised by the tracer when a run uses more than LINE_BUDGET line events."""


class _Tracer:
    def __init__(self, budget):
        self.left = budget

    def __call__(self, frame, event, arg):
        if event == "line":
            self.left -= 1
            if self.left < 0:
                raise BudgetExceeded()
        return self


def _clean(text):
    # Memory addresses change from run to run and must not count as a difference.
    text = _ADDRESS.sub(" at 0x?", text)
    return text[:REPR_LIMIT] + "...(truncated)" if len(text) > REPR_LIMIT else text


def _blank():
    return {"kind": "none", "type": "", "repr": "", "error": "", "message": "", "stdout": ""}


def _syntax_error(source):
    try:
        ast.parse(source)
    except SyntaxError as err:
        return f"{err.msg} (line {err.lineno})"
    return None


@contextlib.contextmanager
def _sandbox():
    """Run in an empty temporary directory with stdout and stderr captured."""
    out = io.StringIO()
    here = os.getcwd()
    scratch = tempfile.mkdtemp(prefix="sightread_")
    try:
        os.chdir(scratch)
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            yield out
    finally:
        sys.settrace(None)
        os.chdir(here)
        shutil.rmtree(scratch, ignore_errors=True)


def _run(module_src, cell_src):
    """Execute a module, then a cell, in a fresh namespace.

    The outcome is the value of the cell's last expression, or of a variable
    named `result` if the cell does not end with an expression.
    """
    outcome = _blank()
    out = io.StringIO()
    try:
        with _sandbox() as out:
            scope = {"__name__": "exercise"}
            exec(compile(module_src, "<exercise>", "exec"), scope)
            tree = ast.parse(cell_src, "<experiment>")
            last = None
            if tree.body and isinstance(tree.body[-1], ast.Expr):
                last = ast.Expression(tree.body.pop().value)
            sys.settrace(_Tracer(LINE_BUDGET))
            exec(compile(tree, "<experiment>", "exec"), scope)
            if last is not None:
                value, found = eval(compile(last, "<experiment>", "eval"), scope), True
            else:
                value, found = scope.get("result"), "result" in scope
            if found:
                outcome.update(kind="value", type=type(value).__name__, repr=_clean(repr(value)))
            sys.settrace(None)
    except BudgetExceeded:
        outcome = _blank()
        outcome["kind"] = "timeout"
    except BaseException as err:          # an experiment may raise on purpose
        outcome = _blank()
        outcome.update(kind="error", error=type(err).__name__, message=_clean(str(err)))
    outcome["stdout"] = _clean(out.getvalue())
    return outcome


# ------------------------------------------------------------------ predict

def _read_prediction(text):
    text = text.strip()
    if not text:
        return False, None
    try:
        return True, ast.literal_eval(text)
    except (ValueError, SyntaxError, MemoryError, RecursionError):
        pass
    candidate = getattr(builtins, text, None) if text.isidentifier() else None
    if isinstance(candidate, type) and issubclass(candidate, BaseException):
        return True, candidate
    if re.fullmatch(r"[A-Z][A-Za-z0-9]*(Error|Exception)", text):
        return True, type(text, (Exception,), {})    # an exception that is not a builtin, e.g. FrozenInstanceError: matched by name
    return False, None


def _is_exception(value):
    return isinstance(value, type) and issubclass(value, BaseException)


def _show(value):
    if isinstance(value, type) and issubclass(value, BaseException):
        return value.__name__, "exception"
    return _clean(repr(value)), type(value).__name__


def predict(code, text):
    """status: correct | wrong | unreadable. `near` marks a right value of the wrong type."""
    ok, guess = _read_prediction(text)
    if not ok:
        return {"status": "unreadable"}
    message = ""
    try:
        with _sandbox():
            scope = {"__name__": "snippet"}
            compiled = compile(code, "<snippet>", "exec")
            sys.settrace(_Tracer(LINE_BUDGET))
            exec(compiled, scope)
            sys.settrace(None)
        actual = scope["result"]
    except BudgetExceeded:
        actual, message = TimeoutError, "line budget exceeded"
    except Exception as err:
        actual, message = type(err), str(err)
    if _is_exception(guess) and _is_exception(actual):
        same = guess.__name__ == actual.__name__
    else:
        same = type(guess) is type(actual) and guess == actual
    near = False
    if not same:
        try:
            near = bool(guess == actual)
        except Exception:
            near = False
    actual_repr, actual_type = _show(actual)
    guess_repr, guess_type = _show(guess)
    return {"status": "correct" if same else "wrong", "near": near,
            "actual": actual_repr, "actual_type": actual_type, "actual_message": message,
            "guess": guess_repr, "guess_type": guess_type}


# --------------------------------------------------------------------- hunt

def compare(reference, mutant, cell):
    """Run one experiment against both versions.

    status: caught | same | flaky | empty | syntax | timeout
    """
    problem = _syntax_error(cell)
    if problem is not None:
        return {"status": "syntax", "message": problem}
    first = _run(reference, cell)
    if first["kind"] == "timeout":
        return {"status": "timeout", "reference": first}
    if first != _run(reference, cell):      # the same code must give the same outcome twice
        return {"status": "flaky", "reference": first}
    if first["kind"] == "none" and not first["stdout"]:
        return {"status": "empty", "reference": first}
    other = _run(mutant, cell)
    return {"status": "caught" if other != first else "same", "reference": first, "mutant": other}


# ------------------------------------------------------------------- verify

def _run_tests(module_src, test_src):
    verdict = {"passed": True, "error": "", "message": "", "line": 0}
    try:
        with _sandbox() as out:
            scope = {"__name__": "exercise"}
            exec(compile(module_src, "<exercise>", "exec"), scope)
            scope["IMPORT_OUTPUT"] = out.getvalue()      # what the module printed while loading
            compiled = compile(test_src, "<tests>", "exec")
            sys.settrace(_Tracer(LINE_BUDGET))
            exec(compiled, scope)
            sys.settrace(None)
    except BudgetExceeded:
        verdict = {"passed": False, "error": "timeout", "message": "line budget exceeded", "line": 0}
    except BaseException as err:
        line = 0
        for frame in traceback.extract_tb(err.__traceback__):
            if frame.filename == "<tests>":
                line = frame.lineno or 0
        verdict = {"passed": False, "error": type(err).__name__, "message": _clean(str(err)), "line": line}
    return verdict


def run_tests(reference, versions, tests):
    """versions: {name: source}. status: ok | syntax | no_assert | reference_failed."""
    problem = _syntax_error(tests)
    if problem is not None:
        return {"status": "syntax", "message": problem}
    asserts = sum(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(tests)))
    if asserts == 0:
        return {"status": "no_assert"}
    on_reference = _run_tests(reference, tests)
    if not on_reference["passed"]:
        return {"status": "reference_failed", "reference": on_reference}
    detail = {name: _run_tests(versions[name], tests) for name in sorted(versions)}
    return {"status": "ok", "asserts": asserts,
            "killed": [name for name in sorted(versions) if not detail[name]["passed"]],
            "survived": [name for name in sorted(versions) if detail[name]["passed"]],
            "detail": detail}


# -------------------------------------------------------------------- write

def write(solution, checks, prelude=""):
    """Judge the reader's module with hidden checks: [[name, assert lines], ...].

    status: ok | syntax | crashed
    """
    problem = _syntax_error(solution)
    if problem is not None:
        return {"status": "syntax", "message": problem}
    loaded = _run_tests(solution, "pass\n")
    if not loaded["passed"]:
        return {"status": "crashed", "error": loaded["error"], "message": loaded["message"]}
    results = []
    for name, code in checks:
        verdict = _run_tests(solution, prelude + "\n" + code)
        results.append({"name": name, "passed": verdict["passed"], "error": verdict["error"], "message": verdict["message"]})
    return {"status": "ok", "results": results, "passed": sum(r["passed"] for r in results), "total": len(results)}


def identity():
    return {"engine": VERSION, "python": sys.version.split()[0], "platform": sys.platform,
            "line_budget": LINE_BUDGET}


_API = {"predict": predict, "compare": compare, "run_tests": run_tests, "write": write, "identity": identity}


def call(name, json_args="{}"):
    """Single entry point: JSON in, JSON out (the same interface the browser uses)."""
    try:
        return json.dumps(_API[name](**json.loads(json_args)), ensure_ascii=False)
    except BaseException as err:
        return json.dumps({"status": "engine_error", "error": type(err).__name__, "message": str(err)})
