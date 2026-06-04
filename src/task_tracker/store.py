from __future__ import annotations

from task_tracker.models import ALLOWED_STATUSES, Task, TaskStatus


class ValidationError(ValueError):
    """Raised when user input violates domain rules."""


class TaskNotFoundError(Exception):
    """Raised when a task ID is not present in the store."""


class InMemoryTaskStore:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def create_task(self, title: str, description: str | None) -> Task:
        normalized_title = title.strip()
        if not normalized_title:
            raise ValidationError("title must not be empty")

        task = Task(id=self._next_id, title=normalized_title, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def list_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError as exc:
            raise TaskNotFoundError(f"task {task_id} was not found") from exc

    def update_status(self, task_id: int, status: str) -> Task:
        if status not in ALLOWED_STATUSES:
            raise ValidationError(f"invalid status: {status}")

        task = self.get_task(task_id)
        updated = task.model_copy(update={"status": status})
        self._tasks[task_id] = updated
        return updated

    def delete_task(self, task_id: int) -> None:
        self.get_task(task_id)
        del self._tasks[task_id]
