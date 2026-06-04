from __future__ import annotations

import pytest

from task_tracker.store import InMemoryTaskStore, TaskNotFoundError, ValidationError


def test_creates_task_with_default_status() -> None:
    store = InMemoryTaskStore()

    task = store.create_task(title="Write tests", description="Cover the store")

    assert task.id == 1
    assert task.title == "Write tests"
    assert task.description == "Cover the store"
    assert task.status == "todo"


def test_rejects_empty_title() -> None:
    store = InMemoryTaskStore()

    with pytest.raises(ValidationError, match="title must not be empty"):
        store.create_task(title="   ", description=None)


def test_lists_tasks_in_creation_order() -> None:
    store = InMemoryTaskStore()

    first = store.create_task(title="First", description=None)
    second = store.create_task(title="Second", description=None)

    assert store.list_tasks() == [first, second]


def test_updates_status_to_allowed_value() -> None:
    store = InMemoryTaskStore()
    task = store.create_task(title="Move across board", description=None)

    updated = store.update_status(task.id, "testing")

    assert updated.status == "testing"
    assert store.get_task(task.id).status == "testing"


def test_rejects_unknown_status() -> None:
    store = InMemoryTaskStore()
    task = store.create_task(title="Keep status clean", description=None)

    with pytest.raises(ValidationError, match="invalid status"):
        store.update_status(task.id, "blocked")


def test_raises_when_task_is_missing() -> None:
    store = InMemoryTaskStore()

    with pytest.raises(TaskNotFoundError, match="task 99 was not found"):
        store.get_task(99)


def test_deletes_existing_task() -> None:
    store = InMemoryTaskStore()
    task = store.create_task(title="Delete me", description=None)

    store.delete_task(task.id)

    assert store.list_tasks() == []
    with pytest.raises(TaskNotFoundError):
        store.get_task(task.id)
