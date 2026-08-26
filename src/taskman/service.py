"""Task service layer."""
from __future__ import annotations

from .store import TaskStore


class TaskService:
    def __init__(self, store: TaskStore) -> None:
        self.store = store

    def create_task(self, title: str, owner: str) -> dict:
        if not title.strip():
            raise ValueError("title must not be empty")
        return self.store.add(title.strip(), owner)

    def complete_task(self, task_id: int) -> dict:
        task = self.store.get(task_id)
        if task is None:
            raise KeyError(f"task {task_id} not found")
        task["done"] = True
        return task

    def owner_tasks(self, owner: str) -> list[dict]:
        return self.store.list_by_owner(owner)
