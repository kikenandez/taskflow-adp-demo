from fastapi import APIRouter

from api.db.repository import repo
from api.models import Task, TaskCreate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[Task])
def list_tasks() -> list[Task]:
    return repo.list()


@router.post("", response_model=Task, status_code=201)
def create_task(payload: TaskCreate) -> Task:
    return repo.add(payload)
