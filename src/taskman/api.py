"""HTTP-ish API handlers."""
from __future__ import annotations

from .search import search_tasks
from .service import TaskService
from .store import TaskStore

_service = TaskService(TaskStore())


def handle_create(request: dict) -> dict:
    return _service.create_task(request["title"], request["owner"])


def handle_complete(request: dict) -> dict:
    task_id = int(request["task_id"])
    return _service.complete_task(task_id)


def handle_list(request: dict) -> dict:
    return {"tasks": _service.owner_tasks(request["owner"])}


def handle_search(request: dict) -> dict:
    return {"results": search_tasks(request["q"], request["owner"])}
