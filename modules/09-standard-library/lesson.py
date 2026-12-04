"""Module 09 - The Standard Library.

Run me:  python modules/09-standard-library/lesson.py

Python's standard library ("batteries included") is the set of modules
that ship with every Python install. Before you `pip install` anything,
check whether the library already solves your problem.

The tour:
  1. datetime   - dates, times, and arithmetic on them
  2. random     - games and simulation (and why secrets exists)
  3. json       - the data format of the web
  4. pathlib    - working with files and folders
  5. collections/itertools/statistics - data helpers
"""

from __future__ import annotations

import json
import random
import statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# 1. datetime - never store dates as strings you compare by hand
# ---------------------------------------------------------------------------
print("=== datetime ===")

today = date.today()
festival = date(today.year + 1, 1, 1)  # next New Year's Day
days_until = festival - today
print(f"Today is {today:%A, %d %B %Y}")
print(f"Days until 1 July 2026: {days_until.days}")

# datetime objects subtract to give a timedelta - use it, don't count days
# in loops.
shipping = timedelta(days=3)
order_day = date(2025, 12, 20)
print(f"Order on {order_day} + 3 days shipping = {order_day + shipping}")

# Parsing a string into a date with strptime ("string parse time").
# The format codes: %d day, %m month, %Y 4-digit year.
sale_date = datetime.strptime("15/01/2025", "%d/%m/%Y")
print(f"Parsed '15/01/2025' -> {sale_date.date()}")

# Timestamps: UTC is the international reference time. timezones are a
# deep topic; for UTC use timezone.utc so your code is explicit.
now_utc = datetime.now(timezone.utc)
print(f"UTC now: {now_utc:%Y-%m-%dT%H:%M:%S}")

# ---------------------------------------------------------------------------
# 2. random - for games and simulation; secrets for anything secret
# ---------------------------------------------------------------------------
print("\n=== random ===")

random.seed(42)  # same seed -> same sequence: makes lessons reproducible
print(f"Random float 0-1:      {random.random():.4f}")
print(f"Die roll (1-6):        {random.randint(1, 6)}")
print(f"Market choice:         {random.choice(['matooke', 'posho', 'rice'])}")
print(f"3 lucky students:      {random.sample(['Amina', 'Ocen', 'Wanjiru', 'Daudi'], 3)}")

# Simulate 100 die rolls and tally with Counter (see section 5).
rolls = Counter(random.randint(1, 6) for _ in range(100))
print(f"100 rolls, most common: {rolls.most_common(2)}")

# SECURITY: random is predictable. For passwords, tokens, OTPs use secrets.
import secrets  # noqa: E402  (imported here to keep the random section together)

print(f"Secure token: {secrets.token_hex(8)}")  # 8 bytes = 16 hex chars

# ---------------------------------------------------------------------------
# 3. json - turning Python objects into text and back
# ---------------------------------------------------------------------------
print("\n=== json ===")

sale = {
    "item": "posho",
    "price_ugx": 3800,
    "quantity": 12,
    "paid_via": "mobile money",
    "in_stock": True,
    "note": None,
}
sale_text = json.dumps(sale, indent=2)  # dumps = "dump string"
print(sale_text)

same_sale = json.loads(sale_text)  # loads = "load string"
print(f"Back to Python: type={type(same_sale).__name__}, item={same_sale['item']}")

# JSON only knows: dict, list, str, int, float, bool, None.
# Tuples become lists, dates are NOT supported - convert them first.
try:
    json.dumps({"when": date.today()})
except TypeError as err:
    print(f"JSON refuses dates: {err}")
print(f"Workaround - ISO string: {json.dumps({'when': today.isoformat()})}")

# ---------------------------------------------------------------------------
# 4. pathlib - files and folders as Path objects
# ---------------------------------------------------------------------------
print("\n=== pathlib ===")

here = Path(__file__).parent
print(f"This lesson lives in: {here.name}")
print(f"Files in this module folder:")
for path in sorted(here.iterdir()):
    kind = "dir " if path.is_dir() else "file"
    print(f"  {kind} {path.name}")

# glob patterns find files by shape. *.py means "anything ending in .py".
lesson_files = sorted(here.glob("*.py"))
print(f"Python files here: {[p.name for p in lesson_files]}")

# Create a folder safely: parents=True makes missing parents, exist_ok
# means "don't complain if it already exists".
scratch = here / "scratch_dir"
scratch.mkdir(exist_ok=True)
(scratch / "note.txt").write_text("temp file", encoding="utf-8")
print(f"Created {scratch / 'note.txt'}? {scratch.exists()}")
(scratch / "note.txt").unlink()  # tidy up
scratch.rmdir()

# ---------------------------------------------------------------------------
# 5. collections, statistics, itertools - the data helpers
# ---------------------------------------------------------------------------
print("\n=== collections / statistics ===")

prices = [1200, 3800, 1200, 5000, 3800, 1200]
print(f"Counter:            {Counter(prices)}")
print(f"most_common(1):     {Counter(prices).most_common(1)}")

sales_by_day = {"Mon": 30, "Tue": 45, "Wed": 45}
tally = defaultdict(list)  # missing key -> empty list, no KeyError dance
for day, amount in [("Mon", 5), ("Tue", 7), ("Mon", 3)]:
    tally[day].append(amount)
print(f"defaultdict tally:  {dict(tally)}")

print(f"mean price:   {statistics.mean(prices):,.0f} UGX")
print(f"median price: {statistics.median(prices):,.0f} UGX")
print(f"stdev:        {statistics.stdev(prices):,.0f} UGX")

# itertools for iteration patterns - here: running totals of daily sales.
from itertools import accumulate  # noqa: E402

daily = [30, 45, 45, 20]
print(f"Running totals: {list(accumulate(daily))}")

# ---------------------------------------------------------------------------
# 6. Finding out more: help() and dir()
# ---------------------------------------------------------------------------
print("\n=== help() and dir() ===")

# dir(obj) lists what an object can do; help(obj) prints the manual.
# Uncomment to try:
# help(statistics.median)
# print(dir(secrets))
print(f"statistics has: {[n for n in dir(statistics) if not n.startswith('_')][:6]} ...")

print("\nDone - now open exercises.py and make these functions yourself.")
