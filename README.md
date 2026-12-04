# Master-Python-Programming

Waceti! This repo is a complete, beginner-friendly Python course you work
through module by module - reading, typing, running, and testing as you go.
Examples use everyday East-African contexts (Nakasero market prices, mobile
money fees, boda fares, school grades) so the code feels familiar, and every
example runs as-is on Python 3.10+.

## Who is this for?

Anyone starting Python from zero - students, self-taught developers, career
changers. No prior programming experience is assumed. If you can install a
program and open a terminal, you can start.

## Prerequisites

- A computer with **Python 3.10 or newer** (`python --version` to check)
- A text editor - [VS Code](https://code.visualstudio.com/) is a good default
- That's it. Everything else in this course uses only the standard library
  plus `pytest` (installed below).

## The learning path

```
01-basics ----------> variables, types, input/output
02-control-flow ----> if/else, loops
03-functions -------> def, arguments, return, scope
04-data-structures -> lists, dicts, tuples, sets
05-strings-files ---> text processing, reading/writing files
06-error-handling --> try/except, raising, custom exceptions
07-oop -------------> classes, methods, inheritance
08-modules-packages> imports, your own packages
09-standard-library> datetime, random, json, pathlib, collections
10-testing-debugging> pytest, exceptions under test, pdb
11-projects --------> 4 capstone projects combining everything
```

Each module (01-10) contains:

| File | What it is |
|---|---|
| `README.md` | objectives, concepts in plain language, glossary, common mistakes |
| `lesson.py` | heavily commented examples - runs as-is |
| `exercises.py` | TODO stubs, tiered easy / medium / challenge |
| `solutions/` | worked solutions with WHY THIS WORKS and COMMON MISTAKE notes |
| `tests/` | pytest tests that skip until you finish an exercise |
| `mini_project.py` | a small build-it-yourself program (modules 01-07) |

Module 11 holds four capstone projects, each with its own brief, starter
file, solution, and tests.

## Setting up

### 1. Install Python

Download from [python.org](https://www.python.org/downloads/) (tick "Add
Python to PATH" on Windows) or use your package manager. Verify:

```bash
python --version   # 3.10 or newer
```

### 2. Create a virtual environment (one time)

A virtual environment is a private sandbox for a project's packages, so
this course's installs never clash with anything else on your machine.

```bash
# from the repo folder
python -m venv .venv

# activate it:
source .venv/bin/activate        # macOS / Linux / Git Bash
.venv\Scripts\activate           # Windows PowerShell: .venv\Scripts\Activate.ps1

# install the one dependency
pip install -r requirements.txt
```

### 3. Or start with zero setup (Codespaces / devcontainer)

Click **Code -> Codespaces -> Create codespace** on GitHub. A ready
environment opens in your browser with Python and pytest already set up
(see `.devcontainer/`).

## How to use this repo: read, try, check, repeat

1. **Read** the module's `README.md`, then run the lesson:
   `python modules/01-basics/lesson.py`
2. **Try** the exercises: open `exercises.py`, fill one TODO at a time.
   Stub functions return `None`, so tests skip until you implement them.
3. **Check** your work:
   ```bash
   cd modules/01-basics
   python -m pytest tests -q      # skipped = not done yet, passed = correct
   ```
   Then compare with `solutions/` - the notes there explain *why*, not just
   *what*, and warn about the mistakes everyone makes.
4. **Repeat** for the next tier (easy -> medium -> challenge), then the
   mini-project. Tick your progress in [PROGRESS.md](PROGRESS.md).

Full test suite at any time, from the repo root:

```bash
python -m pytest -q
```

## Progress checklist

See [PROGRESS.md](PROGRESS.md) for a tick-box list of all 11 modules, and
[CONTRIBUTING.md](CONTRIBUTING.md) if you want to improve the course
itself.

## Where next after module 11?

The foundation you build here leads directly to:

- **Data science**: pandas, matplotlib, scikit-learn
- **Web development**: Flask or Django, then REST APIs
- **Automation**: scripting, scraping, scheduling
- **Deeper Python**: type checkers (mypy), linting (ruff), packaging

## Further resources (all free and reputable)

- [Official Python tutorial](https://docs.python.org/3/tutorial/) - the
  language's own tutorial, surprisingly readable
- [Official Python docs](https://docs.python.org/3/library/) - the standard
  library reference; your lifelong companion
- [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/)
  - free book, practical automation focus
- [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/)
  - Harvard's free course, excellent problem sets
- [Real Python](https://realpython.com/) - deep tutorials (many free)
- [Python Tutor](https://pythontutor.com/) - visualises code execution
  step by step; brilliant for loops and function calls
- [Exercism Python track](https://exercism.org/tracks/python) - practice
  problems with mentor feedback
