from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.task import Task
from app.repositories import task_repository as repo
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, data: TaskCreate) -> Task:
    return repo.create_task(db, data)


def list_tasks(db: Session) -> list[Task]:
    return repo.get_all_tasks(db)


def get_task(db: Session, task_id: int) -> Task:
    task = repo.get_task_by_id(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


def update_task(db: Session, task_id: int, data: TaskUpdate) -> Task:
    task = repo.get_task_by_id(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return repo.update_task(db, task, data)


def delete_task(db: Session, task_id: int) -> None:
    task = repo.get_task_by_id(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    repo.delete_task(db, task)
