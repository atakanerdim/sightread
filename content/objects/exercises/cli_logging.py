"""Command line and logging."""

import argparse
import json
import logging
import sys
from dataclasses import dataclass, field, replace
from pathlib import Path


@dataclass
class RunConfig:            # given, do not change
    lr: float = 3e-4
    batch_size: int = 64
    epochs: int = 10
    tags: list[str] = field(default_factory=list)
    dry_run: bool = False


def build_parser() -> argparse.ArgumentParser:
    """Return a parser (prog="train") with these options:

      --config PATH          optional JSON file with RunConfig fields
      --lr FLOAT
      --batch-size INT
      --epochs INT
      --tags [TAG ...]       zero or more strings
      --dry-run              a flag
      --log-level LEVEL      one of DEBUG, INFO, WARNING; default INFO

    For --lr, --batch-size, --epochs and --tags the default must be None,
    so that resolve_config can tell "not given" from "given".
    """
    raise NotImplementedError("Write your code here")


def resolve_config(argv: list[str]) -> RunConfig:
    """Build the final RunConfig from three layers; a later layer wins:

        RunConfig() defaults  <  the --config JSON file  <  command-line flags

    Only flags that were actually given override (their value is not None;
    for --dry-run, only True overrides). The JSON file may contain any subset
    of RunConfig's fields.
    """
    raise NotImplementedError("Write your code here")


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Return logging.getLogger(name), configured with:

    - the given level,
    - exactly ONE StreamHandler writing to sys.stderr with the format
      "%(levelname)s:%(name)s:%(message)s",
    - propagate = False (so messages are not printed twice by the root logger).

    Calling get_logger twice with the same name must NOT add a second
    handler (otherwise every line appears twice - a classic bug).
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Why must the defaults of --lr etc. be None instead of the real defaults?
# 2. Where should logging handlers be configured: in a library module or in
#    the program's entry point? Why?
# 3. logger.info("loss %.3f", loss) vs logger.info(f"loss {loss:.3f}"):
#    what is the difference when the level is WARNING?
