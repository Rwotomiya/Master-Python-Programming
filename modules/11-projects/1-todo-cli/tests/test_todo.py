"""Tests for Project 1 - To-Do CLI."""

from __future__ import annotations

import json

import pytest

import starter  # noqa: E402  (conftest adds this folder to sys.path)


def test_load_tasks_missing_file(tmp_path):
    got = starter.load_tasks(tmp_path / "missing.json")
    if got is None:
        pytest.skip("load_tasks not implemented yet")
    assert got == []


def test_save_and_load_round_trip(tmp_path):
    tasks = [{"id": 1, "title": "a", "priority": "low", "done": False}]
    if starter.save_tasks(tmp_path / "t.json", tasks) is None and not (
        tmp_path / "t.json"
    ).exists():
        pytest.skip("save_tasks not implemented yet")
    got = starter.load_tasks(tmp_path / "t.json")
    assert got == tasks


def test_add_task_to_empty():
    got = starter.add_task([], "buy posho")
    if got is None:
        pytest.skip("add_task not implemented yet")
    assert got == [
        {"id": 1, "title": "buy posho", "priority": "medium", "done": False}
    ]


def test_add_task_ids_increase():
    tasks = [{"id": 4, "title": "a", "priority": "low", "done": True}]
    got = starter.add_task(tasks, "b", priority="high")
    if got is None:
        pytest.skip("add_task not implemented yet")
    assert got[-1]["id"] == 5
    assert got[-1]["priority"] == "high"
    assert len(got) == 2


def test_add_task_does_not_mutate_input():
    tasks = []
    got = starter.add_task(tasks, "x")
    if got is None:
        pytest.skip("add_task not implemented yet")
    assert tasks == []  # original list untouched


def test_complete_task():
    tasks = [{"id": 1, "title": "a", "priority": "low", "done": False}]
    got = starter.complete_task(tasks, 1)
    if got is None:
        pytest.skip("complete_task not implemented yet")
    assert got[0]["done"] is True
    assert tasks[0]["done"] is False  # original untouched


def test_complete_task_unknown_id():
    tasks = [{"id": 1, "title": "a", "priority": "low", "done": False}]
    if starter.complete_task(tasks, 1) is None:
        pytest.skip("complete_task not implemented yet")
    with pytest.raises(KeyError):
        starter.complete_task(tasks, 99)


def test_pending():
    tasks = [
        {"id": 1, "title": "a", "priority": "low", "done": False},
        {"id": 2, "title": "b", "priority": "low", "done": True},
    ]
    got = starter.pending(tasks)
    if got is None:
        pytest.skip("pending not implemented yet")
    assert got == [tasks[0]]


def test_format_task():
    task = {"id": 3, "title": "call Amina", "priority": "high", "done": False}
    got = starter.format_task(task)
    if got is None:
        pytest.skip("format_task not implemented yet")
    assert got == "[ ] 3: call Amina (high)"
    done = dict(task, done=True)
    assert starter.format_task(done) == "[x] 3: call Amina (high)"
