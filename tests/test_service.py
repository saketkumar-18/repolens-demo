from taskman.service import TaskService
from taskman.store import TaskStore


def test_create_and_complete():
    svc = TaskService(TaskStore())
    task = svc.create_task("write tests", "alice")
    assert svc.complete_task(task["id"])["done"] is True


def test_owner_tasks():
    svc = TaskService(TaskStore())
    svc.create_task("a", "bob")
    assert len(svc.owner_tasks("bob")) == 1
