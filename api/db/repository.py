"""In-memory repository. All DB access goes through a repository class
(arch rule) so swapping to Postgres later touches only this file."""
from datetime import datetime, timezone
from itertools import count

from api.models import Task, TaskCreate


class TaskRepository:
    def __init__(self) -> None:
        self._items: dict[int, Task] = {}
        self._ids = count(1)

    def list(self) -> list[Task]:
        return list(self._items.values())

    def add(self, data: TaskCreate) -> Task:
        task = Task(
            id=next(self._ids),
            created_at=datetime.now(timezone.utc),
            **data.model_dump(),
        )
        self._items[task.id] = task
        return task

    def set_done(self, task_id: int, done: bool) -> Task | None:
        task = self._items.get(task_id)
        if task is None:
            return None
        updated = task.model_copy(update={"done": done})
        self._items[task_id] = updated
        return updated

    def delete(self, task_id: int) -> bool:
        return self._items.pop(task_id, None) is not None


repo = TaskRepository()
