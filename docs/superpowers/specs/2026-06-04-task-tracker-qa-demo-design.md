# Task Tracker QA Demo Design

## Goal

Build a small Python REST API project suitable for a QA coursework submission. The project must be easy to run, tested with pytest and pytest-cov, and include a Locust performance scenario plus README reporting instructions.

## Approach

The project will be a FastAPI application for managing tasks. It will use an in-memory repository so the code stays compact and deterministic for tests. The public API will cover task creation, listing, reading by ID, status updates, and deletion.

## Architecture

- `src/task_tracker/models.py` defines typed domain models and allowed statuses.
- `src/task_tracker/store.py` contains the in-memory repository and validation errors.
- `src/task_tracker/api.py` exposes FastAPI routes and translates domain errors to HTTP responses.
- `tests/` covers repository behavior and API behavior.
- `locustfile.py` describes a realistic read/write load profile.

## Data Rules

Tasks have an integer ID, title, optional description, status, and creation timestamp. Valid statuses are `todo`, `in_progress`, `testing`, and `done`. Empty titles are rejected.

## Testing

Tests cover successful operations, validation failures, missing tasks, status transitions, API HTTP codes, and application state isolation.

## Documentation

`README.md` explains installation, running the API, running tests with coverage, running Locust, and completing the Kaiten/bug-report part of the coursework.
