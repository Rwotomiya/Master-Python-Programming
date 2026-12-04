"""Module 10 - Testing and debugging.

Run me:  python modules/10-testing-and-debugging/lesson.py

You have been RUNNING tests since Module 01. Now you learn how they work,
how to write them, and what to do when your code misbehaves.

Contents:
  1. assert       - the atom of testing
  2. A tiny test runner (how pytest thinks)
  3. Testing exceptions
  4. unittest     - the standard-library framework
  5. Debugging: traceback reading, repr, breakpoint()
"""

from __future__ import annotations

import unittest

# ---------------------------------------------------------------------------
# 1. assert - "this must be true, or stop the program"
# ---------------------------------------------------------------------------
print("=== assert ===")

# assert <condition>, <optional message shown on failure>
total = 5 + 3
assert total == 8, "arithmetic is broken!"
print("assert passed - the program continues")

# IMPORTANT: `python -O file.py` (optimised mode) SKIPS asserts entirely.
# Never use assert for input validation in programs users run - use
# `raise ValueError(...)`. Asserts are for tests and sanity checks.

# ---------------------------------------------------------------------------
# 2. A tiny test runner - what pytest does under the hood
# ---------------------------------------------------------------------------
print("\n=== a tiny test runner ===")


def add_prices(a: int, b: int) -> int:
    """Add two prices in UGX."""
    return a + b


def test_add_prices() -> None:
    assert add_prices(1200, 3800) == 5000


def test_add_prices_negative() -> None:
    assert add_prices(-100, 100) == 0


def run_tests(*test_functions) -> None:
    """Run each test function; report pass/fail. A 20-line pytest."""
    passed = failed = 0
    for test in test_functions:
        try:
            test()
        except AssertionError as err:
            failed += 1
            print(f"FAIL {test.__name__}: {err}")
        except Exception as err:  # a crashed test is also a failed test
            failed += 1
            print(f"ERROR {test.__name__}: {type(err).__name__}: {err}")
        else:
            passed += 1
            print(f"pass {test.__name__}")
    print(f"{passed} passed, {failed} failed")


run_tests(test_add_prices, test_add_prices_negative)

# Why this matters: pytest's job is exactly this loop, plus collection
# (finding test_* functions), fixtures, and beautiful failure reports.

# ---------------------------------------------------------------------------
# 3. Testing exceptions
# ---------------------------------------------------------------------------
print("\n=== testing exceptions ===")


def parse_price(text: str) -> int:
    """Convert '3800 UGX' to 3800, or raise ValueError."""
    cleaned = text.replace("UGX", "").strip()
    return int(cleaned)  # raises ValueError on nonsense


# A test that a function raises correctly - what pytest.raises does:
try:
    parse_price("not a price")
except ValueError:
    print("correctly raised ValueError for 'not a price'")
else:
    print("BUG: should have raised ValueError!")

# In real tests you will write:
#   with pytest.raises(ValueError):
#       parse_price("not a price")

# ---------------------------------------------------------------------------
# 4. unittest - the standard-library framework (older, class-based)
# ---------------------------------------------------------------------------
print("\n=== unittest ===")


class TestParsePrice(unittest.TestCase):
    def test_normal(self) -> None:
        self.assertEqual(parse_price("3800 UGX"), 3800)

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError):
            parse_price("free")


# unittest.main() would run the tests, but that stops this lesson, so we
# run just this class manually instead:
suite = unittest.TestLoader().loadTestsFromTestCase(TestParsePrice)
unittest.TextTestRunner(verbosity=0).run(suite)
print("unittest found the two test_* methods and ran them")

# ---------------------------------------------------------------------------
# 5. Debugging
# ---------------------------------------------------------------------------
print("\n=== debugging ===")

# (a) Read tracebacks BOTTOM-UP. Simulate one safely:
try:
    parse_price("oops")
except ValueError:
    import traceback

    traceback.print_exc()  # prints what an uncaught error would show

# (b) repr() shows the true shape of a value - invisible characters,
#     type confusion ('1' the string vs 1 the int) become visible.
user_input = "3800 "
print(f"str view:   {user_input}")
print(f"repr view:  {user_input!r}  <- notice the trailing space")

# (c) breakpoint(): drop this line anywhere to open the pdb debugger.
#     Useful pdb commands: p <var> (print), n (next line), s (step into),
#     c (continue), q (quit). Commented out so the lesson runs clean:
#     breakpoint()
#     print(parse_price(user_input))

print("\nDone - now open exercises.py and build your own test runner.")
