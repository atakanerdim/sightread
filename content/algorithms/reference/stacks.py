"""Reference solution: stacks."""


def is_balanced(text: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def eval_rpn(tokens: list[str]) -> int:
    stack: list[int] = []
    for tok in tokens:
        if tok in {"+", "-", "*", "/"}:
            if len(stack) < 2:
                raise ValueError(f"not enough operands for {tok!r}")
            b, a = stack.pop(), stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                q = abs(a) // abs(b)
                stack.append(q if (a >= 0) == (b > 0) else -q)   # truncate toward zero
        else:
            try:
                stack.append(int(tok))
            except ValueError:
                raise ValueError(f"unknown token {tok!r}") from None
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack[0]


def days_until_warmer(temps: list[float]) -> list[int]:
    out = [0] * len(temps)
    stack: list[int] = []                  # indices of days still waiting, temps decreasing
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            out[j] = i - j
        stack.append(i)
    return out
