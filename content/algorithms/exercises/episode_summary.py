"""Summarizing episodes."""


def summarize_episodes(episodes, min_len=1):
    """Summarize the returns of the episodes that are long enough.

    An episode is a list of rewards; its return is the sum of its rewards.
    Keep the episodes whose length is >= min_len and return a NEW dict
    {"returns": [return of each kept episode, in order], "mean": their mean}.
    If no episode is kept, "mean" is float("nan").
    The input list must not change, and calls must not affect each other.
    """
    raise NotImplementedError("Write your code here")
