from __future__ import annotations

import random

from locust import HttpUser, between, task


class TaskTrackerUser(HttpUser):
    wait_time = between(0.2, 1.0)

    def on_start(self) -> None:
        self.created_task_ids: list[int] = []

    @task(4)
    def list_tasks(self) -> None:
        self.client.get("/tasks", name="GET /tasks")

    @task(3)
    def create_task(self) -> None:
        response = self.client.post(
            "/tasks",
            json={
                "title": f"Load test task {random.randint(1, 100000)}",
                "description": "Created by Locust",
            },
            name="POST /tasks",
        )
        if response.ok:
            self.created_task_ids.append(response.json()["id"])

    @task(2)
    def update_task_status(self) -> None:
        if not self.created_task_ids:
            return

        task_id = random.choice(self.created_task_ids)
        self.client.patch(
            f"/tasks/{task_id}/status",
            json={"status": random.choice(["in_progress", "testing", "done"])},
            name="PATCH /tasks/[id]/status",
        )

    @task(2)
    def read_task(self) -> None:
        if not self.created_task_ids:
            return

        task_id = random.choice(self.created_task_ids)
        self.client.get(f"/tasks/{task_id}", name="GET /tasks/[id]")

    @task(1)
    def delete_task(self) -> None:
        if not self.created_task_ids:
            return

        task_id = self.created_task_ids.pop(0)
        self.client.delete(f"/tasks/{task_id}", name="DELETE /tasks/[id]")
