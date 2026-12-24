"""Closures and decorators."""

import functools


def make_counter(start: int = 0, step: int = 1):
    """Return a function that returns start + step, start + 2*step, ... on
    successive calls. Each counter is independent.

    c = make_counter(10, 5); c() == 15; c() == 20
    """
    raise NotImplementedError("Write your code here")


def make_multipliers(n: int) -> list:
    """Return n functions; the i-th one multiplies its argument by i.

    fs = make_multipliers(3); [f(10) for f in fs] == [0, 10, 20]
    (Watch out for late binding.)
    """
    raise NotImplementedError("Write your code here")


def count_calls(func):
    """Decorator: count how many times the decorated function is called.

    The wrapper has an attribute `calls` (starting at 0) that goes up by one
    on every call. The wrapper keeps the original __name__ and __doc__.

    @count_calls
    def f(x): return x
    f(1); f(2); f.calls == 2
    """
    raise NotImplementedError("Write your code here")


def retry(times: int, exceptions: tuple = (Exception,)):
    """Decorator factory: call the function up to `times` times in total.

    - If a call raises one of `exceptions`, try again.
    - If every attempt fails, re-raise the LAST exception.
    - Exceptions not in `exceptions` are raised immediately (no retry).
    - The wrapper keeps the original __name__.
    - times < 1 raises ValueError when retry(...) itself is called.

    @retry(times=3, exceptions=(ConnectionError,))
    def download(url): ...
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why does `retry` need three levels of functions while `count_calls` needs two?
# 2. Where would you use @retry in an ML system, and where would retrying be
#    dangerous? (Hint: is the operation safe to repeat?)
# 3. count_calls stores state on the function object. What other place could
#    the counter live in, and what are the trade-offs?
