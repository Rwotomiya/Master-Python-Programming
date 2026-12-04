# Module 01 - Python Basics

## Who is this for?

Complete beginners. If you have never written a line of code, start here.
If you can already use variables, `input()`, and all the operators, skim the
lesson and go straight to the exercises.

## Prerequisites

- Python 3.10 or newer installed. Check with `python --version`.
- Nothing else. No libraries, no frameworks.

## Learning objectives

By the end of this module you can:

1. Run a Python file from the terminal.
2. Create variables of the four core types: `int`, `float`, `str`, `bool`.
3. Print values with `print()` and build text with f-strings.
4. Read input from the user with `input()` and convert it to a number.
5. Use arithmetic, comparison, logical, and identity operators.
6. Know the single most common beginner trap: `input()` always gives you a string.

## Key concepts in plain language

**Variable** - a name that points to a value. `age = 20` stores the number 20
under the name `age`. You do not declare types in Python; the type comes from
the value.

**The core types**

| Type | Meaning | Example |
|---|---|---|
| `int` | whole number | `age = 20` |
| `float` | decimal number | `height = 5.7` |
| `str` | text, in quotes | `name = "Ocen"` |
| `bool` | `True` or `False` | `is_student = True` |

Check the type of anything with `type(value)`.

**f-strings** - the modern way to put values inside text. Put an `f` before
the quote and wrap variables in braces:

```python
name = "Ocen"
age = 20
print(f"{name} is {age} years old")
```

**`input()` returns a string, always.** Even if the user types `20`, you get
the *text* `"20"`. To do maths, convert it: `age = int(input("Age: "))`.

**Operators**

- Arithmetic: `+  -  *  /  //  %  **`
  - `/` always gives a float (`5 / 2` is `2.5`).
  - `//` floor division: divides and rounds down (`5 // 2` is `2`).
  - `%` modulo: the remainder after dividing (`5 % 2` is `1`). Very useful for
    "is this number even?" checks.
- Comparison (give a `bool`): `==  !=  >  <  >=  <=`
- Logical: `and`, `or`, `not`
- Identity: `is`, `is not` - use these only for `None` checks (`x is None`),
  not for comparing numbers or strings. Equality is `==`.

## How to use this module

1. Read `lesson.py` from top to bottom, then run it: `python lesson.py`
2. Open `exercises.py` and fill in the TODOs (easy first, then medium, then challenge).
3. Check your answers against `solutions/` - read the explanations, not just the code.
4. Run `pytest` from the repository root to confirm the tests pass.
5. Finish with `mini_project.py`.

## Mini-project

`mini_project.py` - a market receipt calculator. You total up a small basket
of items, apply a discount, and print a formatted receipt. It uses everything
from this module.

## Glossary

- **Expression**: any code that produces a value, e.g. `3 + 4 * 2`.
- **Statement**: an instruction that does something, e.g. `age = 20`.
- **Float**: a number with a decimal point, e.g. `5.7`.
- **Concatenation**: joining strings together, e.g. `"mo" + "ney"`.
- **Type conversion (casting)**: changing a value from one type to another,
  e.g. `int("20")` turns the text `"20"` into the number `20`.
- **PEP 8**: Python's official style guide - spacing, naming, and layout
  rules that make code easy for everyone to read.

## Common mistakes (see `lesson.py` for live examples)

1. Adding a string to a number: `"20" + 5` crashes. Convert first.
2. Using `is` to compare values (`x is 5`) - it can appear to work for small
   numbers, then fail later. Use `==`.
3. Forgetting that `/` gives a float: `6 / 2` is `3.0`, not `3`.
4. A single `=` assigns a value; `==` compares two values.
