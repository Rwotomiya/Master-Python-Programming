"""Module 04 lesson: lists, tuples, sets, dicts, and comprehensions.

Run with:  python lesson.py
"""

# ---------------------------------------------------------------------------
# 1. Lists - the everyday container
# ---------------------------------------------------------------------------
prices = [2500, 3800, 1500, 900]

print(len(prices))      # 4 items
print(prices[0])        # 2500 - indexing starts at ZERO
print(prices[-1])       # 900 - negative counts from the end
print(prices[1:3])      # [3800, 1500] - slice: items 1 and 2, stop excluded

prices.append(5000)     # add to the end
print(prices)

prices[0] = 2600        # lists are mutable: items can be replaced
print(prices)

print(sum(prices), max(prices), min(prices))   # handy built-ins

# COMMON MISTAKE: prices[4] on a 4-item list. Indexes run 0..3, so index 4
# is an IndexError. Use len(prices) - 1 for the last, or prices[-1].

# COMMON MISTAKE: `copy = prices` copies the NAME, not the list.
copy = prices          # alias: two names, ONE list
copy.append(1)
print(len(prices))     # prices grew too - they are the same object!
prices.pop()           # undo our experiment
del copy               # remove the alias

# A real copy:
copy = prices[:]       # or list(prices)
copy.append(1)
print(len(prices), len(copy))
copy.pop()

# ---------------------------------------------------------------------------
# 2. Tuples - lists that cannot change
# ---------------------------------------------------------------------------
location = (0.3476, 32.5825)   # Kampala's coordinates: latitude, longitude
lat, lon = location            # unpacking: one line, two variables
print(f"lat={lat}, lon={lon}")

# location[0] = 1.0   # TypeError! Tuples are immutable - that is the point.
# WHY: values that belong together and must not drift apart (a coordinate
# pair, an RGB colour, a (day, month, year)) are safest as a tuple.
# Functions use tuples to return several values at once - you did this in
# Module 01 with divide_fairly.


# ---------------------------------------------------------------------------
# 3. Sets - unique items, fast lookups
# ---------------------------------------------------------------------------
bought = ["mango", "posho", "mango", "rice", "posho", "mango"]
unique_items = set(bought)
print(unique_items)           # {'mango', 'posho', 'rice'} - no repeats

print("rice" in unique_items) # True - membership checks are very fast

# COMMON MISTAKE: expecting a set to keep an order. Sets are unordered;
# if order matters, sort: sorted(unique_items).

# ---------------------------------------------------------------------------
# 4. Dictionaries - look things up by name
# ---------------------------------------------------------------------------
stock = {"mango": 500, "posho": 3800, "rice": 7000}

print(stock["mango"])            # 500 - lookup by key
stock["beans"] = 4500            # add a new key
stock["mango"] = 600             # update a value
print(stock)

print(stock.get("apple", 0))     # 0 - get() supplies a default, no crash
# print(stock["apple"])          # KeyError - direct [] on a missing key

for item, price in stock.items():     # iterate keys AND values
    print(f"{item}: {price:,} shillings")

# COMMON MISTAKE: stock["apple"] when you are not sure the key exists.
# Either check first (`if "apple" in stock:`) or use .get() with a default.


# ---------------------------------------------------------------------------
# 5. Nested structures - the shape of real data
# ---------------------------------------------------------------------------
# A list of dicts: every market stall is a dict, the market is a list.
stalls = [
    {"name": "Amina", "item": "mangoes", "price": 600},
    {"name": "Ocen", "item": "posho", "price": 3800},
    {"name": "Wanjiru", "item": "rice", "price": 7000},
]

for stall in stalls:
    print(f"{stall['name']} sells {stall['item']} at {stall['price']:,}")

# The original course practice task: sort a list of dicts by a key.
cheapest_first = sorted(stalls, key=lambda stall: stall["price"])
print(f"Cheapest: {cheapest_first[0]['item']} at {cheapest_first[0]['price']:,}")
# `key=` tells sorted() WHAT to compare; the lambda is a tiny nameless
# function that says "the price of this stall". Module 03 skills, applied.

# ---------------------------------------------------------------------------
# 6. Comprehensions - loops in one line
# ---------------------------------------------------------------------------
numbers = [3, 8, 15, 4, 16, 23, 42]

# "for each number, produce number * 2"
doubled = [n * 2 for n in numbers]
print(doubled)

# "for each number, KEEP it only if it is even"
evens = [n for n in numbers if n % 2 == 0]
print(evens)

# With a condition producing different values (a conditional expression):
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(labels)

# A dict comprehension: word -> its length
items = ["mango", "posho", "rice"]
lengths = {item: len(item) for item in items}
print(lengths)

# COMMON MISTAKE: nesting comprehensions three levels deep. If you need a
# comment to explain your comprehension, a plain for loop is the better tool.
# Readability beats cleverness.

# ---------------------------------------------------------------------------
# 7. Choosing the right structure (decision guide)
# ---------------------------------------------------------------------------
# Need order and will change it?            -> list
# Need order that must never change?        -> tuple
# Need "have I seen this before?" answers?  -> set
# Need to look things up by a name/ID?      -> dict
# Example: counting how often each item was bought.
counts: dict[str, int] = {}
for item in bought:
    counts[item] = counts.get(item, 0) + 1
print(counts)   # {'mango': 3, 'posho': 2, 'rice': 1}
