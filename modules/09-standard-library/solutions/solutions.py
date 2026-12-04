"""Worked solutions for Module 09.

WHY THIS WORKS notes explain the reasoning; COMMON MISTAKE notes show the
traps. Run the tests against these with:
    python -m pytest tests -q
"""

from __future__ import annotations

import json
import random
import secrets
import string
import statistics
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

# Make the exercises importable when this file is run from anywhere.
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
import exercises  # noqa: E402

# ---------------------------------------------------------------------------
# EASY
# ---------------------------------------------------------------------------


def days_between(later: date, earlier: date) -> int:
    # WHY THIS WORKS: date objects support subtraction and give a timedelta,
    # which stores an exact .days count. No loops, no month-length tables.
    return (later - earlier).days


def parse_date(text: str) -> date:
    # WHY THIS WORKS: strptime checks the text against the pattern and
    # raises ValueError for anything that doesn't match - free validation.
    return datetime.strptime(text, "%d/%m/%Y").date()


def top_counts(words: list[str]) -> list[tuple[str, int]]:
    # WHY THIS WORKS: Counter counts in one pass; most_common returns
    # (value, count) pairs sorted by count, descending.
    return Counter(words).most_common(3)


def price_summary(prices: list[float]) -> dict[str, float]:
    # COMMON MISTAKE: statistics.stdev needs >= 2 values; on one value it
    # raises StatisticsError ("variance requires at least two data points").
    return {
        "mean": statistics.mean(prices),
        "median": statistics.median(prices),
        "stdev": statistics.stdev(prices),
    }


# ---------------------------------------------------------------------------
# MEDIUM
# ---------------------------------------------------------------------------


def roll_dice(rolls: int, sides: int = 6) -> dict[int, int]:
    # WHY THIS WORKS: a generator expression feeds 10 randint results
    # straight into Counter - no loop bookkeeping needed.
    rolls_counter = Counter(random.randint(1, sides) for _ in range(rolls))
    return dict(rolls_counter)


def lucky_draw(names: list[str], winners: int) -> list[str]:
    # COMMON MISTAKE: a loop of random.choice can pick the same person
    # twice. random.sample guarantees distinct picks.
    return random.sample(names, winners)


def to_json(record: dict) -> str:
    return json.dumps(record, indent=2)


def from_json(text: str) -> dict:
    return json.loads(text)


def list_py_files(folder: str) -> list[str]:
    # WHY THIS WORKS: glob("*.py") matches only the current folder level;
    # glob("**/*.py") or rglob would also descend into subfolders.
    # COMMON MISTAKE: glob also matches directories named like "x.py" -
    # if that matters, add `if p.is_file()`.
    return sorted(p.name for p in Path(folder).glob("*.py"))


# ---------------------------------------------------------------------------
# CHALLENGE
# ---------------------------------------------------------------------------


def generate_password(length: int = 12) -> str:
    # WHY THIS WORKS: secrets.choice picks unpredictably (cryptographically
    # secure). We guarantee one character per class, fill the rest, then
    # shuffle with a secrets-backed shuffle so positions reveal nothing.
    if length < 4:
        raise ValueError("password needs at least 4 characters")
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    punctuation = "!@#$%^&*()-_=+[]"
    pool = lower + upper + digits + punctuation

    # Guarantee one of each class.
    chars = [
        secrets.choice(lower),
        secrets.choice(upper),
        secrets.choice(digits),
        secrets.choice(punctuation),
    ]
    chars += [secrets.choice(pool) for _ in range(length - 4)]

    # Shuffle WITHOUT the predictable `random` module: Fisher-Yates driven
    # by secrets (random.shuffle uses the predictable Mersenne Twister).
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]
    return "".join(chars)


def directory_report(folder: str) -> dict[str, int]:
    # WHY THIS WORKS: iterdir() walks one level; is_file() skips folders;
    # suffix gives ".py" or "" for extensionless files; lower() keeps
    # ".PY" and ".py" in the same bucket.
    # COMMON MISTAKE: using stem+suffix string slicing instead of Path.suffix
    # and getting ".tar.gz" wrong (suffix is only the last part - fine here).
    counts: Counter[str] = Counter(
        p.suffix.lower() for p in Path(folder).iterdir() if p.is_file()
    )
    return dict(counts)


def next_delivery(today: date, weekdays: int = 3) -> date:
    # WHY THIS WORKS: step one day at a time; count only weekdays
    # (weekday(): Mon=0 ... Sun=6, so < 5 means Mon-Fri).
    # COMMON MISTAKE: adding timedelta(days=weekdays*7/5) - it lands on
    # weekends around holidays and short weeks.
    result = today
    counted = 0
    while counted < weekdays:
        result += timedelta(days=1)
        if result.weekday() < 5:
            counted += 1
    return result


# Sanity check when run directly: python solutions/solutions.py
if __name__ == "__main__":
    print(f"days_between:  {days_between(date(2025, 3, 10), date(2025, 3, 1))}")
    print(f"parse_date:    {parse_date('15/01/2025')}")
    print(f"top_counts:    {top_counts(['a', 'b', 'a', 'c', 'a', 'b'])}")
    print(f"price_summary: {price_summary([1000.0, 2000.0, 3000.0])}")
    random.seed(1)
    print(f"roll_dice:     {roll_dice(10)}")
    random.seed(2)
    print(f"lucky_draw:    {lucky_draw(['Amina', 'Ocen', 'Wanjiru', 'Daudi'], 2)}")
    print(f"json:          {to_json({'item': 'posho', 'price': 3800})!r}")
    print(f"password:      {generate_password(12)}")
    print(f"next_delivery: {next_delivery(date(2025, 1, 15), 3)}")
