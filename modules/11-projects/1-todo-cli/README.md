# Project 1 - To-Do CLI

A to-do list that survives restarts: tasks live in a JSON file, and a
command-line interface adds, lists, and completes them.

## What you will practise

- JSON persistence (Module 09)
- Working with lists of dicts (Module 04)
- Errors for bad IDs (Module 06)
- Type hints and docstrings everywhere (Module 03)

## The brief

Implement every TODO in `starter.py`. Keep the pure functions (they take
and return data) separate from anything that prints - that is what makes
them testable.

1. `load_tasks(path)` - read a JSON file of tasks; a missing file means
   "no tasks yet", so return [] (not a crash).
2. `save_tasks(path, tasks)` - write them back, pretty-printed.
3. `add_task(tasks, title, priority="medium")` - return a NEW list with
   one more task dict: {"id": next number, "title": ..., "priority": ...,
   "done": False}.
4. `complete_task(tasks, task_id)` - return a new list where that task's
   done is True; raise KeyError("no task with id 7") for unknown IDs.
5. `pending(tasks)` - only tasks not yet done.
6. `format_task(task)` - " [ ] 1: buy posho (medium)" / "[x]" when done.

Then (optional, for the full experience) build a `main()` loop with
`argparse` or `input()` - see the solution for one way to do it.

## Run the tests

    cd modules/11-projects/1-todo-cli
    python -m pytest tests -q

## Common mistakes

- Mutating the list you were given instead of returning a new one - the
  tests give you a list and check the return value.
- Crashing on a missing JSON file instead of treating it as "empty".
- Letting IDs restart at 1 after loading an existing file (use max of
  existing IDs + 1).
