"""Module 09 exercises - the standard library.

Fill in each function. Every stub returns None until you write it, so the
tests skip gracefully. Run the tests with:

    cd modules/09-standard-library
    python -m pytest tests -q

Tiered difficulty:
  easy      - datetime arithmetic, strptime, Counter, statistics
  medium    - random sampling, json round-trips, pathlib listing
  challenge - a password generator (the original course's task) and a
              directory report (also from the original course)
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# EASY
# ---------------------------------------------------------------------------
from datetime import date, timedelta


def days_between(later: date, earlier: date) -> int | None:
    """Return the whole number of days from `earlier` to `later`.

    Example:
        >>> from datetime import date
        >>> days_between(date(2025, 3, 10), date(2025, 3, 1))
        9
    """
    # TODO: subtract the dates (you get a timedelta) and return .days.
    return None


def parse_date(text: str) -> date | None:
    """Parse "DD/MM/YYYY" text into a date object.

    Example:
        >>> parse_date("15/01/2025")
        datetime.date(2025, 1, 15)

    Hint: datetime.strptime(text, ...) returns a datetime; take .date().
    """
    # TODO: use strptime with the format "%d/%m/%Y" and return the date part.
    return None


def top_counts(words: list[str]) -> list[tuple[str, int]] | None:
    """Return the 3 most frequent words as (word, count) pairs.

    Example:
        >>> top_counts(["a", "b", "a", "c", "a", "b"])
        [('a', 3), ('b', 2), ('c', 1)]
    """
    # TODO: collections.Counter(words).most_common(3) does this in one line.
    return None


def price_summary(prices: list[float]) -> dict[str, float] | None:
    """Return {"mean": ..., "median": ..., "stdev": ...} for the prices.

    Example:
        >>> price_summary([1000.0, 2000.0, 3000.0])["mean"]
        2000.0

    Use statistics.mean / median / stdev. (stdev needs at least 2 values.)
    """
    # TODO: build and return the dictionary.
    return None


# ---------------------------------------------------------------------------
# MEDIUM
# ---------------------------------------------------------------------------
import json
import random


def roll_dice(rolls: int, sides: int = 6) -> dict[int, int] | None:
    """Roll a die `rolls` times and return counts per face.

    Example (with a fixed seed for a reproducible answer):
        >>> random.seed(1)
        >>> roll_dice(10)
        {2: 1, 5: 1, 1: 2, 3: 1, 4: 4, 6: 1}
    """
    # TODO: use random.randint(1, sides) `rolls` times; tally with Counter.
    # Return a plain dict (dict(counter_object)).
    return None


def lucky_draw(names: list[str], winners: int) -> list[str] | None:
    """Pick `winners` distinct names at random from `names`.

    Example:
        >>> random.seed(2)
        >>> lucky_draw(["Amina", "Ocen", "Wanjiru", "Daudi"], 2)
        ['Amina', 'Daudi']
    """
    # TODO: random.sample(names, winners) - it never picks the same person
    # twice, unlike a loop with random.choice.
    return None


def to_json(record: dict) -> str | None:
    """Serialise a dict to a pretty-printed JSON string.

    Example:
        >>> to_json({"item": "posho", "price": 3800})
        '{\\n  "item": "posho",\\n  "price": 3800\\n}'
    """
    # TODO: json.dumps(record, indent=2)
    return None


def from_json(text: str) -> dict | None:
    """Parse a JSON string back into a Python dict.

    Example:
        >>> from_json('{"a": 1}')
        {'a': 1}
    """
    # TODO: json.loads(text)
    return None


def list_py_files(folder: str) -> list[str] | None:
    """Return sorted names of *.py files directly inside `folder`.

    Example:
        >>> list_py_files(".")  # if this folder held a.py, b.py only
        ['a.py', 'b.py']

    Use pathlib: Path(folder).glob("*.py"), and return .name for each,
    sorted. (Only files directly inside - no subfolders.)
    """
    # TODO
    return None


# ---------------------------------------------------------------------------
# CHALLENGE
# ---------------------------------------------------------------------------
import secrets
import string


def generate_password(length: int = 12) -> str | None:
    """Generate a random password of letters, digits and symbols.

    Example:
        >>> pw = generate_password(12)
        >>> len(pw) if pw else None
        12

    Rules:
      - use secrets (NOT random) - passwords must be unpredictable
      - include at least one lowercase, one uppercase, one digit and one
        punctuation character, then fill the rest randomly from the pool
      - shuffle so the guaranteed characters are not always at the front
    """
    # TODO
    return None


def directory_report(folder: str) -> dict[str, int] | None:
    """Report how many files of each extension are in `folder`.

    Example:
        >>> directory_report("some_folder")
        {'.py': 3, '.md': 1, '.txt': 2}

    Use pathlib.Path(folder).iterdir(); for files only (skip folders),
    count suffix.lower() in a Counter and return a plain dict. Files with
    no extension get the key "".
    """
    # TODO
    return None


def next_delivery(today: date, weekdays: int = 3) -> date | None:
    """Return the date `weekdays` business days after `today`.

    Example:
        >>> next_delivery(date(2025, 1, 15), 3)  # Wed -> Mon
        datetime.date(2025, 1, 20)

    Skip Saturdays and Sundays. (Loop with timedelta(days=1), counting
    only weekdays: d.weekday() < 5 means Mon-Fri.)
    """
    # TODO
    return None
