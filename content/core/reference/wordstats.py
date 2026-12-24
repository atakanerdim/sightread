"""Reference solution: a command-line word statistics tool."""

import string
import sys
from pathlib import Path


def normalize_words(text: str) -> list[str]:
    words = []
    for raw in text.split():
        word = raw.lower().strip(string.punctuation)
        if word:
            words.append(word)
    return words


def compute_stats(text: str, top: int = 3) -> dict:
    words = normalize_words(text)
    counts: dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return {
        "lines": len(text.splitlines()),
        "words": len(words),
        "unique": len(counts),
        "top": ranked[:top],
    }


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print("usage: wordstats PATH [N]", file=sys.stderr)
        return 2
    top = 3
    if len(argv) == 2:
        try:
            top = int(argv[1])
        except ValueError:
            top = 0
        if top <= 0:
            print("error: N must be a positive integer", file=sys.stderr)
            return 2
    path = Path(argv[0])
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: file not found: {argv[0]}", file=sys.stderr)
        return 1
    stats = compute_stats(text, top)
    print(f"lines: {stats['lines']}")
    print(f"words: {stats['words']}")
    print(f"unique: {stats['unique']}")
    if stats["top"]:
        print("top: " + ", ".join(f"{w}={c}" for w, c in stats["top"]))
    else:
        print("top: (none)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
