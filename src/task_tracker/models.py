from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

TaskStatus = Literal["todo", "in_progress", "testing", "done"]
ALLOWED_STATUSES: tuple[str, ...] = ("todo", "in_progress", "testing", "done")


class Task(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: int
    title: str
    description: str | None = None
    status: TaskStatus = "todo"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class TaskCreate(BaseModel):
    title: str
    description: str | None = None


class TaskStatusUpdate(BaseModel):
    status: str
