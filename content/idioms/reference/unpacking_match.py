"""Reference solution: unpacking and match."""


def head_tail(seq) -> tuple:
    if not seq:
        raise ValueError("empty sequence")
    first, *rest = seq
    return first, rest


def unzip(pairs: list[tuple]) -> tuple[list, list]:
    if not pairs:
        return [], []
    firsts, seconds = zip(*pairs)
    return list(firsts), list(seconds)


def stripped_nonempty(lines: list[str]) -> list[str]:
    return [s for line in lines if (s := line.strip())]


def _is_int(text: str) -> bool:
    return text.lstrip("-").isdigit() and text.count("-") <= 1 and not text.endswith("-")


def parse_command(cmd: str) -> tuple:
    match cmd.split():
        case ["quit" | "exit"]:
            return ("quit",)
        case ["move", x, y] if _is_int(x) and _is_int(y):
            return ("move", int(x), int(y))
        case ["say", *words] if words:
            return ("say", " ".join(words))
        case ["set", key, value]:
            return ("set", key, value)
        case _:
            return ("unknown", cmd)
