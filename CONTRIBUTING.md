# Contributing to Master-Python-Programming

Thanks for wanting to improve this course. Contributions of all sizes are welcome:
fixing a typo, adding an exercise, improving an explanation, or building a new project.

## Getting set up

1. Fork the repository and clone your fork.
2. Install Python 3.10 or newer.
3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

4. Install the development tools:

   ```bash
   pip install -r requirements.txt
   ```

## Before you open a pull request

- Run every file you touched to confirm it works with no errors:
  `python modules/<module>/lesson.py`
- Run the test suite: `pytest` (from the repository root). All tests must pass
  (tests of unimplemented exercises are allowed to *skip*, not fail).
- Keep the teaching style: simple, friendly language; jargon defined the first
  time it appears; realistic examples (market prices, mobile money, school
  grades) rather than `foo` and `bar`.
- Follow PEP 8. Line length of about 88 characters is a good target.
- New exercises need: a TODO stub in `exercises.py`, a worked solution in
  `solutions/` that explains *why* it works, and a test in `tests/`.

## Commit messages

Use short, present-tense messages that say what changed, for example
`Add exercise on dictionaries to module 04`.

## Reporting problems

Open an issue and include: the file path, what you expected, what happened,
and your Python version (`python --version`).
