"""Reference solution: summarizing episodes."""

import math


def summarize_episodes(episodes, min_len=1):
    kept = [ep for ep in episodes if len(ep) >= min_len]
    returns = [sum(ep) for ep in kept]
    mean = sum(returns) / len(returns) if returns else float("nan")
    return {"returns": returns, "mean": mean}


def _self_test() -> None:
    eps = [[1], [], [], [2, 2]]
    out = summarize_episodes(eps)
    assert out["returns"] == [1, 4]
    assert eps == [[1], [], [], [2, 2]]
    a = summarize_episodes([[1]])
    b = summarize_episodes([[5]])
    assert a["returns"] == [1] and a is not b
    assert math.isnan(summarize_episodes([[]])["mean"])
    assert summarize_episodes([[1, 2], [3]], min_len=2) == {"returns": [3], "mean": 3.0}


if __name__ == "__main__":
    _self_test()
    print("ok")
