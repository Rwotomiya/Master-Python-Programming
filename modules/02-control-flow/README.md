# Module 02 - Control Flow

## Who is this for?

You have finished Module 01: you can create variables, print, convert
`input()` to numbers, and use comparison operators. Now you teach your
program to make *decisions* and to *repeat* work.

## Prerequisites

- Module 01 (variables, types, operators, f-strings).

## Learning objectives

1. Choose between actions with `if` / `elif` / `else`.
2. Combine conditions with `and`, `or`, `not` instead of nesting endlessly.
3. Repeat work with `for` loops over `range()` and over collections.
4. Repeat until something happens with `while`.
5. Control loops with `break`, `continue`, and `pass`.
6. Write the classic guessing game: loop, ask, check, respond.

## Key concepts in plain language

**`if` / `elif` / `else`** - Python checks each condition top to bottom and
runs the first block whose condition is `True`; all the rest are skipped.

```python
number = 7
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

**Indentation is the grammar.** The four spaces under `if:` are not decoration -
they tell Python which lines belong to the `if`. Mixing tabs and spaces is the
classic beginner crash (`IndentationError`).

**`for` loops** - "for each item in this group, do this". Best when you know
the group: `for day in range(1, 8):` runs 7 times with `day` = 1..7.
`range(start, stop)` includes `start` but *excludes* `stop`.

**`while` loops** - "keep doing this while the condition holds". Best when you
do not know how many times: keep asking until the user guesses correctly.

**`break`** - leave the loop immediately. **`continue`** - skip to the next
turn of the loop. **`pass`** - do nothing; a placeholder so the file still runs.

**Truthy and falsy** - conditions do not need `== True`. An empty string, the
number 0, and `None` all count as false. Prefer `if items:` over
`if len(items) > 0:`.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py` (easy, medium, challenge).
3. Compare with `solutions/` and read the explanations.
4. Run `pytest modules/02-control-flow`.
5. Finish with the guessing-game mini-project, `mini_project.py`.

## Glossary

- **Condition**: an expression that is `True` or `False`, e.g. `score >= 50`.
- **Block**: the indented lines that belong to an `if`, loop, or (later) function.
- **Iteration**: one turn of a loop.
- **Infinite loop**: a `while` loop whose condition never becomes `False` -
  your program hangs. Escape with Ctrl+C.
- **`range(start, stop, step)`**: produces numbers from `start` up to but not
  including `stop`, jumping by `step`.

## Common mistakes

1. `if number = 5:` - one `=` assigns, `==` compares. `SyntaxError`.
2. Forgetting the colon: `if number > 0` needs `if number > 0:`.
3. `range(1, 100)` when you meant to include 100 - the stop value is excluded.
4. Modifying a list while looping over it (see the lesson, section 6).
5. Deeply nested ifs where one `and` would do (see `nested_if` discussion).
