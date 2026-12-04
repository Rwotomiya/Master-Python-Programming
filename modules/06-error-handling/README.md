# Module 06 - Error Handling

## Who is this for?

Your programs from Modules 01-05 crashed whenever the "wrong" data arrived -
the original course's `int(input("Enter a number: "))` died the moment
someone typed letters. Now you learn to expect trouble and handle it.

## Prerequisites

- Modules 01-05 (especially functions and `while` loops).

## Learning objectives

1. Read a traceback from the bottom up and find the real error.
2. Distinguish syntax errors, runtime errors (exceptions), and logic errors.
3. Catch exceptions with `try` / `except` - narrowly, not bare `except:`.
4. Convert user input safely with a `while`-retry pattern.
5. Raise your own exceptions with `raise ValueError(...)`.
6. Clean up with `finally`, and know when NOT to catch (let it crash loudly
   during development).

## Key concepts in plain language

**Traceback** - Python's accident report, printed when a program crashes.
Read the LAST line first: it names the exception (`ValueError`) and says
what went wrong. The lines above show the exact file and line number.

**Exception** - an error that happens while the program runs, e.g.
`ValueError` from `int("abc")`, `ZeroDivisionError`, `KeyError`,
`FileNotFoundError`, `IndexError`, `TypeError`.

**try / except** - "try this; if THAT SPECIFIC error happens, run the
recovery plan":

```python
try:
    age = int(text)
except ValueError:
    print("That is not a number")
```

**Narrow is kind.** A bare `except:` catches *everything*, including the
typo you needed to see. Always name the exception.

**raise** - your own code announcing a problem: `raise ValueError("amount
must be positive")`. Failing loudly and early beats silently returning
nonsense (the -1.0 hack from Module 01 retires here).

**finally** - runs whether or not an error happened; the place for cleanup.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/06-error-handling` - note that some tests here use
   `pytest.raises(...)` to check that your functions raise the RIGHT errors.
4. Build the mini-project: a bullet-proof input loop for a savings app.

## Glossary

- **Raise**: to trigger an exception deliberately.
- **Catch / handle**: to intercept an exception so the program can recover.
- **Crash**: what happens when an exception is never caught - the program
  stops and prints a traceback.
- **Fail fast**: the design principle that a program should announce broken
  input immediately instead of limping on with corrupt data.
- **EAFP**: "Easier to Ask Forgiveness than Permission" - Python's habit of
  trying the operation and handling the error, rather than checking
  everything first. `try/except KeyError` over `if key in dict`.

## Common mistakes

1. `except:` with no exception type - swallows every bug, even yours.
2. Catching an exception and doing nothing (`except ValueError: pass`) -
   the program limps on in a broken state.
3. Wrapping 50 lines in one `try` - you no longer know what failed. Wrap
   the smallest thing that can fail.
4. Using exceptions for normal flow (`except` as an `if`). Exceptions are
   for exceptional situations.
5. Fixing the symptom (a default value) instead of the cause (validate
   input at the edge of the program).
