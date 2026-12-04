# Module 11 - Projects

## Who is this for?

You have finished Modules 01-10. Time to build. Each project below is a
complete program using only the standard library - no installs.

## Prerequisites

- Modules 01-10, especially 05 (files), 06 (errors), 09 (standard library).

## How to use a project

Each project folder has:
- `README.md` - the brief: what to build, in what order
- `starter.py` - functions with TODO stubs and docstrings
- `solutions/solution.py` - a complete, commented implementation
- `tests/` - pytest tests that skip until you implement things

Workflow: read the brief, implement `starter.py` function by function,
running `python -m pytest tests -q` after each, then run the solution to
compare behaviour. Peek at the solution only when stuck - and when you do
peek, close it and retype the idea yourself.

## The projects (easiest first)

| Project | Builds on | Theme |
|---|---|---|
| 1-todo-cli | files, json, argparse | a to-do list that survives restarts |
| 2-expense-tracker | csv, errors, statistics | mobile-money style spending log |
| 3-market-game | random, loops, dicts | buy low, sell high at Nakasero market |
| 4-price-analysis | csv, pathlib, statistics | turn a price file into insight |

## Glossary

- **Capstone**: a final project that combines everything learned.
- **CLI** (command-line interface): a program you drive by typing commands.
- **Persistence**: data that survives when the program exits - files.
- **Domain logic**: the rules of the problem (fees, prices), as opposed to
  plumbing (reading files, printing menus).

## Where next (not in this repo - just pointers)

The original course README listed Pro-level topics: data science (pandas,
matplotlib), machine learning (scikit-learn), web development (Flask,
Django), and more. You now have the Python foundation to start any of
those - see "Further resources" in the root README.
