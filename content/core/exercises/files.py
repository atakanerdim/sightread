"""Files, CSV and JSON."""

import csv
import json
from pathlib import Path


def count_lines(path: Path) -> int:
    """Return the number of lines in a text file.

    Read the file line by line (do not load it all at once). A missing file
    raises FileNotFoundError - let it propagate.
    """
    raise NotImplementedError("Write your code here")


def column_means(csv_path: Path) -> dict[str, float]:
    """Return {column: mean} for every NUMERIC column of a CSV with a header row.

    - A column is numeric if every non-empty cell in it can be read with float().
    - Empty cells are ignored (they are missing values, not zeros).
    - Columns with no non-empty cells, and non-numeric columns, are left out.

    For this file:
        city,temp,rain
        Izmir,21.5,0
        Ankara,,2
        Van,15.5,4
    column_means(...) == {"temp": 18.5, "rain": 2.0}
    """
    raise NotImplementedError("Write your code here")


def save_summary(csv_path: Path, json_path: Path) -> dict:
    """Write {"rows": <number of data rows>, "means": column_means(csv_path)}
    to json_path as JSON (indent=2) and return the same dict.

    Create the parent folders of json_path if they do not exist.
    """
    raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. What does `with` guarantee that a plain open()/close() pair does not?
# 2. Your file is 20 GB. Which of these is safe: f.read(), f.readlines(),
#    `for line in f`? Why?
# 3. column_means reads the CSV once and keeps every cell. How would you
#    compute the means while keeping only O(number of columns) memory?
