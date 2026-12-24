"""Errors and exceptions."""


class ConfigError(ValueError):
    """Raised for any problem in a config file."""
    # You do not need to add anything here. Subclassing ValueError means
    # that code which already catches ValueError will also catch this.


def parse_value(raw: str):
    """Convert a raw string to the most specific type.

    Leading/trailing whitespace is ignored. Try in this order:
    - int:   "42" -> 42, "-3" -> -3
    - float: "0.01" -> 0.01, "1e-3" -> 0.001
    - bool:  "true" / "false" in any letter case -> True / False
    - otherwise the stripped string itself: " baseline " -> "baseline"
    """
    raise NotImplementedError("Write your code here")


def parse_line(line: str) -> tuple[str, object]:
    """Split "key = value" into (key, parsed value).

    parse_line("lr = 0.01") == ("lr", 0.01)
    parse_line("name=a=b") == ("name", "a=b")     # split at the FIRST "="
    Raise ConfigError if there is no "=" or the key is empty after stripping.
    """
    raise NotImplementedError("Write your code here")


def load_config(lines: list[str]) -> dict:
    """Parse all lines into a dict.

    - Skip empty / whitespace-only lines and lines whose first non-space
      character is "#".
    - If a line is invalid, raise ConfigError whose message starts with
      "line N: " (N counts from 1, comment and blank lines included).
      Chain it to the original error with `raise ... from err`.
    - A key that appears twice is an error too: "line N: duplicate key 'lr'".
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why is `except Exception:` (or a bare `except:`) around the whole
#    function a bad idea here? What would a user lose?
# 2. What does `raise ... from err` add to the traceback, and why is it
#    useful when the error is reported three function calls later?
# 3. parse_value tries int, then float. Why not the other order?
