"""Reference solution: closures and decorators."""

import functools


def make_counter(start: int = 0, step: int = 1):
    value = start

    def counter() -> int:
        nonlocal value
        value += step
        return value

    return counter


def make_multipliers(n: int) -> list:
    return [lambda x, i=i: x * i for i in range(n)]    # i=i captures the current value


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def retry(times: int, exceptions: tuple = (Exception,)):
    if times < 1:
        raise ValueError("times must be >= 1")

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise

        return wrapper

    return decorator
