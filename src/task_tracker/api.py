from __future__ import annotations

from fastapi import FastAPI, HTTPException, Response, status

from task_tracker.models import Task, TaskCreate, TaskStatusUpdate
from task_tracker.store import InMemoryTaskStore, TaskNotFoundError, ValidationError


def create_app() -> FastAPI:
    app = FastAPI(title="Task Tracker QA Demo", version="1.0.0")
    store = InMemoryTaskStore()

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
    def create_task(payload: TaskCreate) -> Task:
        try:
            return store.create_task(payload.title, payload.description)
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.get("/tasks", response_model=list[Task])
    def list_tasks() -> list[Task]:
        return store.list_tasks()

    @app.get("/tasks/{task_id}", response_model=Task)
    def get_task(task_id: int) -> Task:
        try:
            return store.get_task(task_id)
        except TaskNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @app.patch("/tasks/{task_id}/status", response_model=Task)
    def update_task_status(task_id: int, payload: TaskStatusUpdate) -> Task:
        try:
            return store.update_status(task_id, payload.status)
        except TaskNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_task(task_id: int) -> Response:
        try:
            store.delete_task(task_id)
        except TaskNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return app


app = create_app()
