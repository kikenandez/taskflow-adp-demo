"""Pydantic schemas. Endpoints return these, never raw dicts (arch rule)."""
from datetime import datetime
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    done: bool = False


class TaskUpdate(BaseModel):
    done: bool


class Task(TaskCreate):
    id: int
    created_at: datetime
