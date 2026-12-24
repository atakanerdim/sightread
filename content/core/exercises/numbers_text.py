"""Numbers and text."""


def digit_sum(n: int) -> int:
    """Return the sum of the decimal digits of n. The sign is ignored.

    digit_sum(1234) == 10
    digit_sum(-507) == 12
    digit_sum(0) == 0

    Use // and %. Do NOT convert the number to a string.
    """
    raise NotImplementedError("Write your code here")


def format_score(name: str, correct: int, total: int) -> str:
    """Return a one-line score report with a one-decimal percentage.

    format_score("Ada", 17, 20) == "Ada: 17/20 (85.0%)"
    format_score("Can", 1, 3) == "Can: 1/3 (33.3%)"

    Raise ValueError if total <= 0, or if correct is not between 0 and total
    (both ends included).
    """
    raise NotImplementedError("Write your code here")


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards.

    Ignore upper/lower case and every character that is not a letter or a
    digit.

    is_palindrome("A man, a plan, a canal: Panama!") is True
    is_palindrome("abc") is False
    is_palindrome("") is True
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. What is the time complexity of digit_sum? Express it in terms of n.
#    (Hint: how many digits does a number n have?)
# 2. Python gives -7 // 10 == -1. What would happen to your digit_sum loop
#    for a negative n if you removed abs()? Why?
# 3. is_palindrome with [::-1] builds a reversed copy, so it uses O(n) extra
#    memory. Describe a two-pointer version that uses O(1) extra memory.
