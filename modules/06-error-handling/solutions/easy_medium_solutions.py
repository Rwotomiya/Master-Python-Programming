"""Worked solutions: EASY + MEDIUM exercises. Read the WHY, not just the code."""


# --- Solution 1: parse_int ------------------------------------------------------
def parse_int(text: str) -> int | None:
    """Convert text to int, surviving bad input."""
    try:
        return int(text)
    except ValueError:
        return None


# WHY THIS WORKS:
# int() raises ValueError on non-numeric text; we intercept exactly that and
# hand back None, the caller's signal for "no answer".
# COMMON MISTAKE: `except Exception:` or a bare `except:`. It would also eat
# a genuine bug (say a NameError from a typo) and look like "bad input".


# --- Solution 2: last_letter -------------------------------------------------------
def last_letter(word: str) -> str | None:
    """Last character, or None for the empty string (EAFP style)."""
    try:
        return word[-1]
    except IndexError:
        return None


# WHY THIS WORKS:
# An empty string has no index -1, so indexing raises IndexError, which we
# turn into None. The exercise asked for EAFP on purpose: no `if not word:`
# guard. Both styles are fine here, but EAFP scales better when the "check"
# would be expensive or racy (files, networks).


# --- Solution 3: lookup_price ----------------------------------------------------------
def lookup_price(stock: dict[str, int], item: str) -> int:
    """Price of an item; a friendly KeyError if we do not stock it."""
    try:
        return stock[item]
    except KeyError:
        raise KeyError(f"we don't stock '{item}'") from None


# WHY THIS WORKS:
# The except block catches the ugly KeyError("banana") and raises a new,
# human-readable one. `from None` suppresses the chained "During handling of
# the above exception..." traceback section - use it when the original error
# adds no information for whoever reads the report.
# NOTE: raising KeyError is still the right TYPE. Callers who want the
# silent-.get() style can keep using stock.get(item) themselves.


# --- Solution 4: divide_or_none ------------------------------------------------------------
def divide_or_none(a: float, b: float) -> float | None:
    """a / b, or None on zero-division or wrong types."""
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return None


# WHY THIS WORKS:
# A TUPLE of exception types in one except clause handles both failure
# modes with one recovery plan. Separate except blocks are for separate
# recovery plans (see safe_divide in the lesson).
# DESIGN QUESTION worth sitting with: is collapsing "you passed a string"
# and "you divided by zero" into one None a good idea? For a tiny helper,
# yes. In a bigger system, different failures deserve different handling -
# silently returning None can hide real bugs (Module 10's debugger will
# thank you for raising instead).


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(parse_int("42"), parse_int("abc"))
    print(last_letter("mango"), last_letter(""))
    try:
        lookup_price({"mango": 600}, "banana")
    except KeyError as error:
        print(error)
    print(divide_or_none(10, 4), divide_or_none(1, 0), divide_or_none("10", 2))
