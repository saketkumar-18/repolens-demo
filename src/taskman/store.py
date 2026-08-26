"""In-memory task store."""
from __future__ import annotations


class TaskStore:
    """Stores tasks keyed by integer id. Ids are unique and immutable."""

    def __init__(self) -> None:
        self._tasks: dict[int, dict] = {}
        self._next_id = 1

    def add(self, title: str, owner: str) -> dict:
        task = {"id": self._next_id, "title": title, "owner": owner, "done": False}
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> dict | None:
        return self._tasks.get(task_id)

    def list_by_owner(self, owner: str) -> list[dict]:
        return [t for t in self._tasks.values() if t["owner"] == owner]

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None
