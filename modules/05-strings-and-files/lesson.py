"""Module 05 lesson: strings, f-string formatting, and file handling.

Run with:  python lesson.py   (it creates a demo_files/ folder next to it)
"""
from pathlib import Path

# ---------------------------------------------------------------------------
# 1. Strings behave like read-only lists
# ---------------------------------------------------------------------------
market = "Nakasero"

print(market[0])        # 'N' - first character
print(market[-1])       # 'o' - last character
print(market[0:4])      # 'Naka' - slice: indexes 0..3
print(market[:4])       # 'Naka' - a missing start means "from the beginning"
print(market[-4:])      # 'sero' - last four characters
print(len(market))      # 8

# Strings are IMMUTABLE:
# market[0] = "n"   # TypeError! Build a new string instead:
loud_market = market.upper()
print(loud_market, market)   # original untouched

# ---------------------------------------------------------------------------
# 2. The everyday string methods
# ---------------------------------------------------------------------------
messy = "  Fresh Mangoes  "

print(repr(messy.strip()))        # 'Fresh Mangoes' - ends cleaned
print(messy.lower())              # '  fresh mangoes  '
print(messy.strip().lower())      # chain them: 'fresh mangoes'
print(messy.replace("Mangoes", "Tomatoes"))
print("mango, posho, rice".split(", "))   # ['mango', 'posho', 'rice']
print("-".join(["mango", "posho", "rice"]))  # 'mango-posho-rice'
print("mango".startswith("man"))  # True
print("mango".find("go"))         # 3 - index of the match (-1 if absent)
print("42".isdigit())             # True - useful before int()

# COMMON MISTAKE: forgetting that methods return NEW strings.
#   messy.strip()          # computes and throws the result away
#   messy = messy.strip()  # correct: keep the result

# ---------------------------------------------------------------------------
# 3. f-strings with formatting: tidy columns
# ---------------------------------------------------------------------------
# Everything from Module 01, plus alignment and padding.
# {value:>10} means "right-align in 10 characters" - perfect for receipts.

items = [("Tomatoes", 2, 2500), ("Posho", 1, 3800), ("Onions", 3, 1500)]

print(f"{'Item':<12}{'Qty':>4}{'Price':>10}")
print("-" * 26)
for name, qty, price in items:
    print(f"{name:<12}{qty:>4}{price:>10,}")

# :<12 left-aligned in 12 chars, :>10 right-aligned in 10, :, adds thousands
# separators. The {'Item':<12} trick formats literal text as a column header.

# ---------------------------------------------------------------------------
# 4. Writing a file with `with`
# ---------------------------------------------------------------------------
# `with` closes the file automatically, even if something crashes midway.
# Mode "w" CREATES or OVERWRITES. Mode "a" appends to the end.

out_dir = Path(__file__).parent / "demo_files"   # next to this lesson
out_dir.mkdir(exist_ok=True)                     # make sure the folder exists

prices_file = out_dir / "prices.txt"

with open(prices_file, "w", encoding="utf-8") as f:
    f.write("item,price\n")
    for name, qty, price in items:
        f.write(f"{name},{price}\n")

print(f"Wrote {prices_file}")

# COMMON MISTAKE: opening with "w" when you meant to add lines. "w" wipes
# the file first. To add to an existing file, use "a".

# ---------------------------------------------------------------------------
# 5. Reading files: whole, line by line
# ---------------------------------------------------------------------------

with open(prices_file, encoding="utf-8") as f:
    whole = f.read()            # one big string, newlines included
print(repr(whole[:30]))         # a peek at the raw text

with open(prices_file, encoding="utf-8") as f:
    lines = f.readlines()       # a list of lines (keep the \n at the end)
print(f"{len(lines)} lines; first: {lines[0].strip()}")

# The memory-friendly pattern for big files - one line at a time:
for line in open(prices_file, encoding="utf-8"):
    name, price = line.strip().split(",")
    if name != "item":                      # skip the header row
        print(f"  {name}: {int(price):,}")

# COMMON MISTAKE: forgetting .strip() on lines. Each line still ends with
# "\n", so int("2500\n") crashes - or worse, a comparison quietly fails.

# ---------------------------------------------------------------------------
# 6. Appending, and the csv module
# ---------------------------------------------------------------------------
# The csv module handles commas, quotes, and edge cases for you.

import csv  # noqa: E402  (imported here to keep the lesson's flow readable)

sales_file = out_dir / "sales.csv"

with open(sales_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "qty", "unit_price"])   # header row
    writer.writerows(items)                           # every row at once

# newline="" is the documented setting for csv writing on all platforms.

with open(sales_file, newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)      # each row arrives as a list of strings

with open(sales_file, "a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow(["Mangoes", 5, 600])       # append one row

print(f"Appended a sale to {sales_file}")

# ---------------------------------------------------------------------------
# 7. pathlib: file locations without headaches
# ---------------------------------------------------------------------------
# Path objects join with / and work on every operating system.

print(out_dir)                    # .../modules/05-strings-and-files/demo_files
print(prices_file.name)           # prices.txt
print(prices_file.exists())       # True - we just wrote it
print(sorted(p.name for p in out_dir.glob("*.csv")))   # list csv files

# COMMON MISTAKE: "C:\\Users\\me\\data.txt" hard-coded paths. They break on
# any other computer. Anchor to your script with Path(__file__).parent.
