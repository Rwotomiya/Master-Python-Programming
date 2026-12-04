# Module 10 - Testing and Debugging

## Who is this for?

Every module so far shipped with tests you ran with `pytest`. Now you learn
to write them yourself, and how to hunt down bugs when tests fail.

## Prerequisites

- Modules 01-09 (especially 03-functions and 06-error-handling).

## Learning objectives

1. Write clear asserts and understand failure messages.
2. Write pytest tests: naming, plain asserts, `pytest.raises`.
3. Test exceptions on purpose - and use `pytest.raises` correctly.
4. Know that `unittest` exists (the older, class-based framework).
5. Debug with prints, `repr()`, and `pdb` / `breakpoint()`.

## Key concepts in plain language

**A test** is code that runs your code with known inputs and checks the
output is what you expected. When someone later changes the code, the test
tells you immediately if behaviour broke.

**pytest** is the most popular Python test framework. Rules of the game:

- Files named `test_*.py`, functions named `test_*`.
- Use plain `assert` - pytest rewrites failures to show you actual values.
- `pytest.raises(ValueError):` checks a function raises the right error.
- Run everything with `pytest` from the repo root.

**A failing test is a good test.** It caught a real difference between what
you promised (the docstring) and what the code does.

**`pdb`** is Python's built-in debugger. Put `breakpoint()` anywhere in your
code and the program pauses there; you can print variables (`p name`),
step line by line (`n`), and continue (`c`). Type `q` to quit.

**Debugging workflow** (ask these in order):
1. Read the traceback bottom-up: the last line is the actual error.
2. Reproduce it with the smallest input possible.
3. Print or `breakpoint()` to inspect the state just before the crash.
4. Fix, then **keep the test** that reproduces the bug.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/10-testing-and-debugging`.

## Glossary

- **Assertion**: a statement that must be true; if not, the program stops
  with `AssertionError`.
- **Test suite**: the whole collection of tests for a project.
- **Edge case**: the awkward input - empty list, zero, negative numbers,
  unicode text. Bugs live at the edges.
- **Regression**: a bug that comes back after being fixed. Tests prevent
  regressions because the old test still runs.
- **Traceback**: Python's report of where an exception happened, listing
  the chain of calls from crash site back to your code.

## Common mistakes

1. Writing tests that can never fail (`assert True`, or testing that a
   function exists). A test must be able to fail.
2. `pytest.raises` without the `with` block catching nothing:
   `pytest.raises(ValueError)` alone does nothing.
3. Catching too broadly in tests: `except Exception` hides real bugs.
4. Fixing a bug without adding the test that would have caught it - the
   regression will come back.
5. Testing implementation details (that a loop used a dict) instead of
   behaviour (that the function returns the right answer).
