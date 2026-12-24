"""Dataclasses."""

import json
from dataclasses import asdict, dataclass, field, fields, replace
from pathlib import Path


# 1. Turn this into a dataclass with these fields, in this order, and defaults:
#      lr: float = 3e-4
#      batch_size: int = 64
#      epochs: int = 10
#      hidden_sizes: list[int] = [256, 256]   (each config gets its OWN list)
#      tags: list[str] = []                   (each config gets its OWN list)
#      seed: int = 0
#    Validate in __post_init__ and raise ValueError if: lr <= 0, batch_size < 1,
#    epochs < 1, or any hidden size < 1.
class TrainConfig:
    pass


# 2. Turn this into a FROZEN dataclass (immutable and hashable) with fields:
#      obs: tuple[float, ...], action: int, reward: float,
#      next_obs: tuple[float, ...], done: bool
class Transition:
    pass


def save_config(cfg: TrainConfig, path: Path) -> None:
    """Write the config as JSON (indent=2, UTF-8)."""
    raise NotImplementedError("Write your code here")


def load_config(path: Path) -> TrainConfig:
    """Read a JSON config. Missing keys take their default values.
    Unknown keys raise ValueError whose message lists them, sorted - this
    catches typos such as "learning_rate" instead of "lr", which would
    otherwise be silently ignored. Validation errors also propagate."""
    raise NotImplementedError("Write your code here")


def with_overrides(cfg: TrainConfig, **changes) -> TrainConfig:
    """Return a NEW config with some fields changed; cfg itself is unchanged.
    The new config must be validated too: with_overrides(cfg, lr=-1) raises."""
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. What does dataclass do if you write hidden_sizes: list[int] = [256, 256]?
#    Why is that the right decision?
# 2. Why is a frozen dataclass a good choice for a replay-buffer transition?
# 3. load_config rejects unknown keys. Describe a real bug this prevents.
