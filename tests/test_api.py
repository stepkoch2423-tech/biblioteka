from __future__ import annotations

from fastapi.testclient import TestClient

from task_tracker.api import create_app


def make_client() -> TestClient:
    return TestClient(create_app())


def test_create_and_list_tasks() -> None:
    client = make_client()

    response = client.post(
        "/tasks",
        json={"title": "Create README", "description": "Add coursework instructions"},
    )

    assert response.status_code == 201
    created = response.json()
    assert created["id"] == 1
    assert created["status"] == "todo"

    list_response = client.get("/tasks")
    assert list_response.status_code == 200
    assert list_response.json() == [created]


def test_health_endpoint() -> None:
    client = make_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_rejects_empty_title() -> None:
    client = make_client()

    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 400
    assert response.json()["detail"] == "title must not be empty"


def test_get_task_by_id() -> None:
    client = make_client()
    created = client.post("/tasks", json={"title": "Find me"}).json()

    response = client.get(f"/tasks/{created['id']}")

    assert response.status_code == 200
    assert response.json()["title"] == "Find me"


def test_update_task_status() -> None:
    client = make_client()
    created = client.post("/tasks", json={"title": "QA bug"}).json()

    response = client.patch(f"/tasks/{created['id']}/status", json={"status": "done"})

    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_delete_task() -> None:
    client = make_client()
    created = client.post("/tasks", json={"title": "Temporary"}).json()

    delete_response = client.delete(f"/tasks/{created['id']}")

    assert delete_response.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_rejects_invalid_status() -> None:
    client = make_client()
    created = client.post("/tasks", json={"title": "Invalid status"}).json()

    response = client.patch(f"/tasks/{created['id']}/status", json={"status": "blocked"})

    assert response.status_code == 400
    assert response.json()["detail"] == "invalid status: blocked"


def test_returns_404_for_missing_task() -> None:
    client = make_client()

    response = client.get("/tasks/404")

    assert response.status_code == 404
    assert response.json()["detail"] == "task 404 was not found"


def test_returns_404_when_updating_missing_task() -> None:
    client = make_client()

    response = client.patch("/tasks/404/status", json={"status": "done"})

    assert response.status_code == 404
    assert response.json()["detail"] == "task 404 was not found"


def test_returns_404_when_deleting_missing_task() -> None:
    client = make_client()

    response = client.delete("/tasks/404")

    assert response.status_code == 404
    assert response.json()["detail"] == "task 404 was not found"


def test_app_instances_do_not_share_state() -> None:
    first_client = make_client()
    second_client = make_client()

    first_client.post("/tasks", json={"title": "Only first app"})

    assert second_client.get("/tasks").json() == []
