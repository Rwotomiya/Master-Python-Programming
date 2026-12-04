"""Project 1 solution - To-Do CLI.

WHY THIS WORKS / COMMON MISTAKE comments explain the key decisions.
The pure functions below are what the tests exercise; main() at the
bottom shows how they plug into a command-line interface.

Run the CLI:  python solutions/solution.py add "buy posho"
              python solutions/solution.py list
              python solutions/solution.py done 1
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

STORE = Path("todos.json")


def load_tasks(path: str | Path) -> list[dict]:
    # WHY THIS WORKS: a first run has no file yet - that is normal, not an
    # error. Treating "missing" as "empty" is what makes the CLI friendly.
    # COMMON MISTAKE: catching FileNotFoundError around read_text is fine
    # too, but only if you re-raise other errors (corrupt JSON should
    # still crash loudly rather than pretend the list is empty).
    file = Path(path)
    if not file.exists():
        return []
    return json.loads(file.read_text(encoding="utf-8"))


def save_tasks(path: str | Path, tasks: list[dict]) -> None:
    # WHY THIS WORKS: indent=2 makes the file readable in any editor and
    # diffable in git - worth the extra bytes for a learner tool.
    Path(path).write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(tasks: list[dict], title: str, priority: str = "medium") -> list[dict]:
    # WHY THIS WORKS: max(existing ids, default=0) + 1 keeps IDs unique
    # even after loading an old file. Returning a new list (not append)
    # keeps the function side-effect free and easy to test.
    # COMMON MISTAKE: len(tasks) + 1 as the id - delete one task and IDs
    # collide.
    next_id = max((t["id"] for t in tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "title": title,
        "priority": priority,
        "done": False,
    }
    return [*tasks, new_task]


def complete_task(tasks: list[dict], task_id: int) -> list[dict]:
    # WHY THIS WORKS: we validate the id BEFORE building the result, so an
    # unknown id raises a clear KeyError instead of silently doing nothing.
    # dict(task, done=True) copies the task and overrides one key.
    # COMMON MISTAKE: looping and mutating the same list while iterating.
    if not any(t["id"] == task_id for t in tasks):
        raise KeyError(f"no task with id {task_id}")
    return [dict(t, done=True) if t["id"] == task_id else t for t in tasks]


def pending(tasks: list[dict]) -> list[dict]:
    # WHY THIS WORKS: a filter is a list comprehension - one line, readable.
    return [t for t in tasks if not t["done"]]


def format_task(task: dict) -> str:
    # WHY THIS WORKS: a conditional expression picks the checkbox; the f-string
    # keeps the layout in one place.
    # COMMON MISTAKE: f"{task['done']}" prints True/False instead of [x].
    box = "x" if task["done"] else " "
    return f"[{box}] {task['id']}: {task['title']} ({task['priority']})"


# ---------------------------------------------------------------------------
# The CLI: same functions, now driven by typed commands.
# ---------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="A tiny to-do list.")
    parser.add_argument("command", choices=["add", "list", "done", "pending"])
    parser.add_argument("value", nargs="?", help="task title (add) or id (done)")
    parser.add_argument("--store", default=str(STORE), help="path to the JSON file")
    args = parser.parse_args(argv)

    tasks = load_tasks(args.store)

    if args.command == "add":
        if not args.value:
            parser.error("add needs a task title")
        tasks = add_task(tasks, args.value)
        save_tasks(args.store, tasks)
        print(f"added: {args.value}")
    elif args.command == "list":
        for task in tasks:
            print(format_task(task))
        if not tasks:
            print("nothing to do - enjoy your day!")
    elif args.command == "pending":
        for task in pending(tasks):
            print(format_task(task))
    elif args.command == "done":
        if not args.value:
            parser.error("done needs a task id")
        try:
            tasks = complete_task(tasks, int(args.value))
        except (KeyError, ValueError) as err:
            sys.exit(f"error: {err}")
        save_tasks(args.store, tasks)
        print(f"completed task {args.value}")


if __name__ == "__main__":
    main()
