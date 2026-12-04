"""Project 1 starter - To-Do CLI.

Implement each TODO. Stubs return None so the tests skip until ready.
Data shape: a task is a dict with keys id, title, priority, done.
"""

from __future__ import annotations

import json
from pathlib import Path


def load_tasks(path: str | Path) -> list[dict] | None:
    """Read tasks from a JSON file. Missing file -> [].

    Example:
        >>> load_tasks("no_such_file.json")
        []
    """
    # TODO: use Path(path).exists() and json.loads(Path(path).read_text()).
    return None


def save_tasks(path: str | Path, tasks: list[dict]) -> None:
    """Write tasks to a JSON file, pretty-printed (indent=2)."""
    # TODO: Path(path).write_text(json.dumps(tasks, indent=2))
    return None


def add_task(tasks: list[dict], title: str, priority: str = "medium") -> list[dict]:
    """Return a NEW list with the task added (done starts False).

    The new task's id is max(existing ids, default 0) + 1.

    Example:
        >>> add_task([], "buy posho")
        [{'id': 1, 'title': 'buy posho', 'priority': 'medium', 'done': False}]
    """
    # TODO: build the new task dict, return [*tasks, new_task].
    # COMMON MISTAKE: tasks.append(...) mutates the caller's list AND
    # returns None. We want a new list back.
    return None


def complete_task(tasks: list[dict], task_id: int) -> list[dict]:
    """Return a NEW list with task `task_id` marked done.

    Raise KeyError(f"no task with id {task_id}") if the id is unknown.

    Example:
        >>> tasks = [{"id": 1, "title": "a", "priority": "low", "done": False}]
        >>> complete_task(tasks, 1)
        [{'id': 1, 'title': 'a', 'priority': 'low', 'done': True}]
    """
    # TODO: find the task first (raise KeyError if absent), then build the
    # new list. A dict(task, done=True) copy keeps the rest unchanged.
    return None


def pending(tasks: list[dict]) -> list[dict] | None:
    """Return only tasks where done is False.

    Example:
        >>> pending([{"id": 1, "done": False}, {"id": 2, "done": True}])
        [{'id': 1, 'done': False}]
    """
    # TODO
    return None


def format_task(task: dict) -> str | None:
    """Format one task as "[x] 3: title (priority)" - "[ ]" if not done.

    Example:
        >>> format_task({"id": 3, "title": "call Amina", "priority": "high", "done": False})
        '[ ] 3: call Amina (high)'
    """
    # TODO: the checkbox is "x" if task["done"] else " ".
    return None
