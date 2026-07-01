from fastapi import APIRouter, HTTPException

from api.db.repository import repo
from api.models import Task, TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[Task])
def list_tasks() -> list[Task]:
    return repo.list()


@router.post("", response_model=Task, status_code=201)
def create_task(payload: TaskCreate) -> Task:
    return repo.add(payload)


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate) -> Task:
    task = repo.set_done(task_id, payload.done)
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    if not repo.delete(task_id):
        raise HTTPException(status_code=404, detail="task not found")
