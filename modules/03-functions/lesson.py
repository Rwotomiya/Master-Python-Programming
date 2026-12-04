"""Module 03 lesson: defining and using functions.

Run with:  python lesson.py
"""

# ---------------------------------------------------------------------------
# 1. The simplest function
# ---------------------------------------------------------------------------
# `def` defines; nothing runs until you CALL the function.

def welcome():
    """Print a welcome message. Takes nothing, returns nothing useful."""
    print("Karibu! Welcome to Python functions.")


welcome()   # the parentheses run it; without them you'd get the name only


# ---------------------------------------------------------------------------
# 2. Parameters and return values - the heart of it
# ---------------------------------------------------------------------------

def average(scores: list[float]) -> float:
    """Return the average of a list of scores.

    >>> average([80, 90, 100])
    90.0
    """
    return sum(scores) / len(scores)


class_average = average([80, 90, 100])   # the RETURNED value lands here
print(f"Class average: {class_average}")

# COMMON MISTAKE: print() instead of return.
#   def average(scores):
#       print(sum(scores) / len(scores))     # shows on screen, returns None!
# Then `result = average(...)` gives result = None, and maths on it crashes.
# Rule of thumb: functions compute and RETURN; the top level of your program
# does the printing. That is exactly what makes functions testable - the
# tests in this module call your functions and check their return values.


# ---------------------------------------------------------------------------
# 3. Multiple parameters, keyword arguments
# ---------------------------------------------------------------------------

def school_report(name: str, score: int, subject: str = "Mathematics") -> str:
    """Build one line of a report card.

    'subject' has a DEFAULT VALUE, so callers may skip it.
    """
    return f"{name} scored {score}% in {subject}"


print(school_report("Amina", 87))                          # uses the default
print(school_report("Ocen", 74, subject="Physics"))        # keyword argument
print(school_report(subject="Chemistry", name="Wanjiru", score=91))  # any order


# ---------------------------------------------------------------------------
# 4. Scope: names inside a function stay inside
# ---------------------------------------------------------------------------

def grade_band(score: int) -> str:
    """Return the letter grade for a score."""
    letter = "F"                      # `letter` exists ONLY inside here
    if score >= 80:
        letter = "A"
    elif score >= 50:
        letter = "D"
    return letter


print(grade_band(85))
# print(letter)   # NameError - `letter` was born and died inside the function
# To get a value OUT of a function, return it (as above). Avoid `global`:
# it makes code very hard to follow and to test.


# ---------------------------------------------------------------------------
# 5. A function can call other functions
# ---------------------------------------------------------------------------

def is_pass(score: int) -> bool:
    """A score of 50 or more passes."""
    return score >= 50


def pass_rate(scores: list[int]) -> float:
    """Return the fraction of passing scores, between 0.0 and 1.0."""
    passing = [is_pass(s) for s in scores]   # calling our own function
    return sum(passing) / len(scores)


scores = [87, 42, 64, 91, 55, 38]
print(f"Pass rate: {pass_rate(scores):.0%}")


# ---------------------------------------------------------------------------
# 6. COMMON MISTAKE: the mutable default argument
# ---------------------------------------------------------------------------

def add_item_buggy(item: str, basket: list[str] = []) -> list[str]:
    """NEVER do this: the default list is created ONCE and shared forever."""
    basket.append(item)
    return basket


print(add_item_buggy("mango"))    # ['mango']
print(add_item_buggy("banana"))   # ['mango', 'banana']  <- surprise!

# WHY: the empty list [] is built once, when the function is DEFINED, and
# every call without a basket reuses the SAME list. The fix: default to None
# and build a fresh list inside.

def add_item(item: str, basket: list[str] | None = None) -> list[str]:
    """Add an item to a basket, creating a new basket if none is given."""
    if basket is None:
        basket = []
    basket.append(item)
    return basket


print(add_item("mango"))     # ['mango']
print(add_item("banana"))    # ['banana'] - fresh basket each time. Correct.
# Note `list[str] | None`: Python 3.10+ syntax meaning "list of strings, or
# None". On older Pythons you would write Optional[list[str]].


# ---------------------------------------------------------------------------
# 7. The original course exercises, as functions: prime and factorial
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    """Return True if n is a prime number (2, 3, 5, 7, 11, ...).

    >>> is_prime(7)
    True
    >>> is_prime(9)
    False
    """
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def factorial(n: int) -> int:
    """Return n! = 1 * 2 * ... * n.

    >>> factorial(5)
    120
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


print([n for n in range(1, 20) if is_prime(n)])
print(f"factorial(5) = {factorial(5)}")
