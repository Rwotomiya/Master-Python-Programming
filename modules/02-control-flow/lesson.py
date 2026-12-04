"""Module 02 lesson: if/elif/else, for, while, break, continue, pass.

Run with:  python lesson.py
"""

# ---------------------------------------------------------------------------
# 1. if / elif / else - making decisions
# ---------------------------------------------------------------------------
# Python checks each condition from top to bottom and runs the FIRST block
# whose condition is True. Everything else is skipped.

number = 7

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

# Notice: exactly one of the three blocks runs. Change `number` to -3 and to
# 0 and re-run to see each path.

# Indentation (the 4 spaces) is not decoration: it tells Python which lines
# belong to the `if`. Same indent level = same block.

# ---------------------------------------------------------------------------
# 2. The original nested_if example - and a cleaner way
# ---------------------------------------------------------------------------
# The course's first version checked "positive AND even" like this:

number = 8
if number > 0:
    if number % 2 == 0:
        print("Positive and even number")
    else:
        print("Positive but odd number")
elif number < 0:
    print("Negative number")

# That works, but nesting grows fast. When an inner check depends on the
# outer one, `and` flattens it:

if number > 0 and number % 2 == 0:
    print("Positive and even (flattened)")
elif number > 0:
    print("Positive but odd (flattened)")
elif number < 0:
    print("Negative (flattened)")

# Both styles are correct. Prefer the flat one: less indentation is easier
# to read and easier to extend with new cases.

# COMMON MISTAKE: input() crashes on bad text. The first version of this
# lesson did int(input("Enter a number: ")) with no protection - typing
# "abc" was a crash. Module 06 (error handling) shows the proper fix; for
# now, validate with str.isdigit():
raw = "42"  # imagine this came from input()
if raw.isdigit():
    number = int(raw)
    print(f"Got the number {number}")
else:
    print(f"'{raw}' is not a whole number")

# ---------------------------------------------------------------------------
# 3. for loops - repeat over a known group
# ---------------------------------------------------------------------------
# range(1, 101) gives 1..100 (the stop value is EXCLUDED).

even_count = 0
for n in range(1, 101):
    if n % 2 == 0:
        even_count += 1
print(f"Even numbers between 1 and 100: {even_count}")   # 50

# You can loop over anything grouped: strings, lists (Module 04).
for letter in "safari":
    print(letter, end=" ")   # end=" " keeps printing on one line
print()

# enumerate() gives you the position AND the item - much better than
# counting with a manual index variable.
for position, item in enumerate(["matooke", "posho", "rice"], start=1):
    print(f"{position}. {item}")

# ---------------------------------------------------------------------------
# 4. while loops - repeat until something happens
# ---------------------------------------------------------------------------
# Use `while` when you cannot know in advance how many turns you need.

boda_fare = 1000
saved = 0
days = 0
while saved < boda_fare:
    saved += 200          # save 200 shillings per day
    days += 1
print(f"Saving 200/day, the fare is reached in {days} days.")

# COMMON MISTAKE: forgetting to change the condition inside the loop.
# If we never added to `saved`, this loop would never end. Ctrl+C stops a
# runaway loop in the terminal.

# ---------------------------------------------------------------------------
# 5. break, continue, pass
# ---------------------------------------------------------------------------

# break: leave the loop immediately.
for attempt in range(1, 4):
    print(f"Attempt {attempt}: trying the ATM...")
    break  # imagine a success on the first try
print("Done trying.\n")

# continue: skip the rest of THIS turn, go to the next one.
for n in range(1, 11):
    if n % 2 == 1:
        continue          # skip odd numbers
    print(n, end=" ")
print("\n")

# pass: "do nothing on purpose". Keeps the file runnable when a block is
# not written yet. (In your own exercises, prefer a TODO comment + return.)
def not_written_yet():
    pass

# ---------------------------------------------------------------------------
# 6. COMMON MISTAKE: changing a list while looping over it
# ---------------------------------------------------------------------------
prices = [100, 250, 300]
for price in prices:
    if price < 200:
        prices.remove(price)   # BAD: the list changes under the loop's feet
print(prices)   # [250, 300]? or [250]? Run it - the 100 is removed, but the
                # loop skips an element because positions shift. Unreliable!

# The Pythonic way: build a NEW list instead of editing the one you loop over.
prices = [100, 250, 300]
kept = []
for price in prices:
    if price >= 200:
        kept.append(price)
print(kept)   # [250, 300] - correct every time

# ---------------------------------------------------------------------------
# 7. Putting it together: FizzBuzz (the classic interview warm-up)
# ---------------------------------------------------------------------------
# Print 1..15, but: multiples of 3 -> "Fizz", of 5 -> "Buzz", of both ->
# "FizzBuzz". Order of the checks matters - think about why 15 comes first.

for n in range(1, 16):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
