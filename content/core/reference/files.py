"""Reference solution: files, csv and json."""

import csv
import json
from pathlib import Path


def count_lines(path: Path) -> int:
    n = 0
    with open(path, encoding="utf-8") as f:
        for _ in f:
            n += 1
    return n


def column_means(csv_path: Path) -> dict[str, float]:
    sums: dict[str, float] = {}
    counts: dict[str, int] = {}
    numeric: dict[str, bool] = {}
    with open(csv_path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for name in reader.fieldnames or []:
            sums[name], counts[name], numeric[name] = 0.0, 0, True
        for row in reader:
            for name, cell in row.items():
                cell = (cell or "").strip()
                if not cell or not numeric[name]:
                    continue
                try:
                    sums[name] += float(cell)
                    counts[name] += 1
                except ValueError:
                    numeric[name] = False
    means = {}
    for name in sums:
        if numeric[name] and counts[name] > 0:
            means[name] = sums[name] / counts[name]
    return means


def save_summary(csv_path: Path, json_path: Path) -> dict:
    with open(csv_path, encoding="utf-8", newline="") as f:
        rows = sum(1 for _ in csv.DictReader(f))
    summary = {"rows": rows, "means": column_means(csv_path)}
    json_path = Path(json_path)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    return summary
