"""Unpacking and match."""


def head_tail(seq) -> tuple:
    """Split a sequence into its first item and a LIST of the rest, using
    starred unpacking (first, *rest = ...).

    head_tail("abc") == ("a", ["b", "c"])
    head_tail([7]) == (7, [])
    Raise ValueError for an empty sequence.
    """
    raise NotImplementedError("Write your code here")


def unzip(pairs: list[tuple]) -> tuple[list, list]:
    """The inverse of zip for pairs.

    unzip([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
    unzip([]) == ([], [])
    Hint: zip(*pairs).
    """
    raise NotImplementedError("Write your code here")


def stripped_nonempty(lines: list[str]) -> list[str]:
    """Strip every line and keep only the non-empty results, calling
    .strip() only ONCE per line (use the walrus operator in a comprehension).

    stripped_nonempty(["  a ", "   ", "b"]) == ["a", "b"]
    """
    raise NotImplementedError("Write your code here")


def parse_command(cmd: str) -> tuple:
    """Parse a tiny command language with match-case on cmd.split():

    "quit" or "exit"          -> ("quit",)
    "move X Y" (X, Y ints,
      possibly negative)       -> ("move", X, Y) with X and Y as int
    "say <any words>"         -> ("say", "<the words joined by one space>")
    "set KEY VALUE"           -> ("set", KEY, VALUE)  (both str)
    anything else             -> ("unknown", cmd)

    parse_command("move 3 -4") == ("move", 3, -4)
    parse_command("move a b") == ("unknown", "move a b")   # use a guard: case ... if ...
    parse_command("say  hello   world") == ("say", "hello world")
    parse_command("say") == ("unknown", "say")              # no words to say
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. In a `case ["move", x, y]` pattern, why are x and y capture names and
#    not comparisons? How would you compare against a constant instead?
# 2. What does zip(*pairs) do when pairs is empty, and how did you handle it?
# 3. Rewrite stripped_nonempty without the walrus. What is the cost difference?
