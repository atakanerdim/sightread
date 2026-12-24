"""Reference solution: counting and grouping."""

from collections import Counter, defaultdict, namedtuple


def anagram_groups(words: list[str]) -> list[list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return sorted(sorted(g) for g in groups.values())


def build_vocab(texts: list[str], min_count: int = 1) -> dict[str, int]:
    counts = Counter(w.lower() for t in texts for w in t.split())
    kept = [w for w, c in counts.items() if c >= min_count]
    kept.sort(key=lambda w: (-counts[w], w))
    vocab = {"<unk>": 0}
    for i, w in enumerate(kept, start=1):
        vocab[w] = i
    return vocab


EpisodeResult = namedtuple("EpisodeResult", ["env", "ret", "length"])


def mean_return_by_env(results: list) -> dict[str, float]:
    sums: defaultdict[str, float] = defaultdict(float)
    counts: defaultdict[str, int] = defaultdict(int)
    for r in results:
        sums[r.env] += r.ret
        counts[r.env] += 1
    return {env: sums[env] / counts[env] for env in sums}
