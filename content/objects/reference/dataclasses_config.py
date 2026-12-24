"""Reference solution: dataclasses."""

import json
from dataclasses import asdict, dataclass, field, fields, replace
from pathlib import Path


@dataclass
class TrainConfig:
    lr: float = 3e-4
    batch_size: int = 64
    epochs: int = 10
    hidden_sizes: list[int] = field(default_factory=lambda: [256, 256])
    tags: list[str] = field(default_factory=list)
    seed: int = 0

    def __post_init__(self):
        if self.lr <= 0:
            raise ValueError(f"lr must be positive, got {self.lr}")
        if self.batch_size < 1:
            raise ValueError(f"batch_size must be >= 1, got {self.batch_size}")
        if self.epochs < 1:
            raise ValueError(f"epochs must be >= 1, got {self.epochs}")
        if any(h < 1 for h in self.hidden_sizes):
            raise ValueError(f"hidden sizes must be >= 1, got {self.hidden_sizes}")


@dataclass(frozen=True)
class Transition:
    obs: tuple[float, ...]
    action: int
    reward: float
    next_obs: tuple[float, ...]
    done: bool


def save_config(cfg: TrainConfig, path: Path) -> None:
    Path(path).write_text(json.dumps(asdict(cfg), indent=2), encoding="utf-8")


def load_config(path: Path) -> TrainConfig:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    known = {f.name for f in fields(TrainConfig)}
    unknown = sorted(set(data) - known)
    if unknown:
        raise ValueError(f"unknown config keys: {unknown}")
    return TrainConfig(**data)


def with_overrides(cfg: TrainConfig, **changes) -> TrainConfig:
    return replace(cfg, **changes)          # replace calls __init__, so __post_init__ runs
