"""Module 06 lesson: tracebacks, try/except, raise, finally.

Run with:  python lesson.py
"""

# ---------------------------------------------------------------------------
# 1. A guided tour of tracebacks
# ---------------------------------------------------------------------------
# The original course had this crash waiting to happen:
#
#     number = int(input("Enter a number: "))
#
# Typing "abc" produced:
#
#     Traceback (most recent call last):
#       File "nested_if.py", line 2, in <module>
#         number = int(input("Enter a number: "))
#     ValueError: invalid literal for int() with base 10: 'abc'
#
# HOW TO READ IT: bottom line = what and why (ValueError, the text 'abc').
# Lines above = where (file and line number). Start at the bottom, then jump
# to the line numbers. That habit turns scary walls of red text into maps.

# Every exception has a name - learn these five and you can debug most days:
#   ValueError      right type, wrong VALUE        int("abc")
#   TypeError       wrong TYPE entirely            "age: " + 5
#   KeyError        missing dict key               stock["apple"]
#   IndexError      list index out of range        prices[99]
#   FileNotFoundError  no such file                open("ghost.txt")

# ---------------------------------------------------------------------------
# 2. try / except - the recovery plan
# ---------------------------------------------------------------------------

def parse_number(text: str) -> int | None:
    """Convert text to int, or None if it is not a whole number."""
    try:
        return int(text)
    except ValueError:
        return None


for candidate in ["42", "abc", " 7 ", "3.5", ""]:
    print(f"{candidate!r:>8} -> {parse_number(candidate)}")
# Note "3.5" fails: int() refuses decimals. float("3.5") is the right tool
# there - catching the error does not change what int() can parse.

# COMMON MISTAKE: the bare except.
#   try:
#       number = int(text)
#   except:               # catches EVERYTHING - including your own bugs!
#       return None
# If you misspell a variable inside the try block, this silently returns
# None and you never learn about the typo. Always name the exception.

# ---------------------------------------------------------------------------
# 3. Multiple exception types
# ---------------------------------------------------------------------------

def safe_divide(a: float, b: float) -> float | None:
    """Divide, surviving both bad types and zero denominators."""
    try:
        return a / b
    except ZeroDivisionError:
        print("  (cannot divide by zero)")
        return None
    except TypeError:
        print("  (both arguments must be numbers)")
        return None


print(safe_divide(10, 4))       # 2.5
print(safe_divide(10, 0))       # None + message
print(safe_divide(10, "2"))     # None + message

# One handler for several types:  except (ValueError, TypeError):
# Order matters only when types overlap - put the more specific first.

# ---------------------------------------------------------------------------
# 4. The retry pattern: validate until the input is good
# ---------------------------------------------------------------------------

def ask_for_number(prompt: str) -> int:
    """Keep asking until the user types a valid whole number.

    (Interactive - not called automatically. See the note at the bottom.)
    """
    while True:
        text = input(prompt)
        try:
            return int(text)      # success: return and leave the loop
        except ValueError:
            print(f"'{text}' is not a whole number - try again.")


# `while True` + `return` inside the try is THE standard input loop:
# success exits, failure loops around and asks again. No flags, no nesting.

# ---------------------------------------------------------------------------
# 5. raise - failing loudly when YOUR rules are broken
# ---------------------------------------------------------------------------

def mobile_money_fee(amount: int) -> int:
    """Withdrawal fee by tier; negative amounts are refused loudly."""
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount <= 2_500:
        return 25
    if amount <= 10_000:
        return 60
    if amount <= 100_000:
        return 150
    return 300


print(mobile_money_fee(5_000))          # 60
try:
    mobile_money_fee(-100)
except ValueError as error:
    print(f"Refused: {error}")

# Compare with the Module 01 exercise that returned -1.0 for bad input.
# Raising is better: the caller CANNOT accidentally use -1 as a real fee -
# the program stops at the exact line where the data went wrong (fail fast).

# ---------------------------------------------------------------------------
# 6. finally, and cleanup you already know
# ---------------------------------------------------------------------------

def read_first_line(path: str) -> str | None:
    """Read the first line of a file, surviving a missing file."""
    try:
        file = open(path, encoding="utf-8")
    except FileNotFoundError:
        print(f"  (no such file: {path})")
        return None
    try:
        return file.readline().strip()
    finally:
        file.close()                  # ALWAYS runs - success or failure


read_first_line("ghost_file.txt")                  # handled
print(read_first_line(__file__)[:40])              # this very lesson's code

# Notice: this lesson opened files WITHOUT `with` to demonstrate finally -
# in your own code, prefer `with open(...) as f:` from Module 05, which
# closes the file for you and usually removes the need for try/finally.

# ---------------------------------------------------------------------------
# 7. EAFP - the Pythonic style
# ---------------------------------------------------------------------------
# Two styles for "get the price or a default":

stock = {"mango": 600}

# LBYL - "Look Before You Leap": check first.
if "banana" in stock:
    price = stock["banana"]
else:
    price = 0

# EAFP - "Easier to Ask Forgiveness than Permission": try, then handle.
try:
    price = stock["banana"]
except KeyError:
    price = 0

print(price)   # 0 - both work; Python culture leans EAFP, and .get() beats
               # both here: stock.get("banana", 0). Choose the clearest tool.
