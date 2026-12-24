"""Stacks."""


def is_balanced(text: str) -> bool:
    """True if every bracket ()[]{} in text is closed in the right order.
    Other characters are ignored.

    is_balanced("f(x[0]) {}") is True;  is_balanced("(]") is False
    """
    raise NotImplementedError("Write your code here")


def eval_rpn(tokens: list[str]) -> int:
    """Evaluate an expression in Reverse Polish Notation.

    eval_rpn(["2", "1", "+", "3", "*"]) == 9          # (2 + 1) * 3
    eval_rpn(["7", "-2", "/"]) == -3
    - Operators: + - * /. Numbers are integers (possibly negative).
    - Division truncates TOWARD ZERO, like C: 7 / -2 -> -3 (careful: Python's
      // floors, giving -4).
    - Malformed input (too few operands, leftover numbers, unknown token)
      -> ValueError.
    """
    raise NotImplementedError("Write your code here")


def days_until_warmer(temps: list[float]) -> list[int]:
    """For each day, how many days until a strictly warmer day (0 if never).

    days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    Use a monotonic stack: O(n).
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. days_until_warmer has a while loop inside a for loop. Explain why it is
#    still O(n) (amortized analysis).
# 2. How does Python's -7 // 2 differ from C's -7 / 2, and how did you get
#    truncation toward zero?
# 3. Where does a stack appear in deep learning frameworks? (Hint: autograd,
#    or how recursion is executed.)
