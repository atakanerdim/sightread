"""Reference solution: command line and logging."""

import argparse
import json
import logging
import sys
from dataclasses import dataclass, field, replace
from pathlib import Path


@dataclass
class RunConfig:
    lr: float = 3e-4
    batch_size: int = 64
    epochs: int = 10
    tags: list[str] = field(default_factory=list)
    dry_run: bool = False


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="train")
    p.add_argument("--config", type=Path, default=None)
    p.add_argument("--lr", type=float, default=None)
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--epochs", type=int, default=None)
    p.add_argument("--tags", nargs="*", default=None)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--log-level", choices=["DEBUG", "INFO", "WARNING"], default="INFO")
    return p


def resolve_config(argv: list[str]) -> RunConfig:
    args = build_parser().parse_args(argv)
    cfg = RunConfig()
    if args.config is not None:
        file_values = json.loads(Path(args.config).read_text(encoding="utf-8"))
        cfg = replace(cfg, **file_values)
    cli = {
        "lr": args.lr,
        "batch_size": args.batch_size,
        "epochs": args.epochs,
        "tags": args.tags,
    }
    overrides = {k: v for k, v in cli.items() if v is not None}
    if args.dry_run:
        overrides["dry_run"] = True
    return replace(cfg, **overrides)


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
        logger.addHandler(handler)
    return logger
