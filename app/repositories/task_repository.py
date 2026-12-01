from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, data: TaskCreate) -> Task:
    task = Task(
        title=data.title,
        description=data.description,
        status=data.status,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_all_tasks(db: Session) -> List[Task]:
    return db.query(Task).order_by(Task.id).all()


def get_task_by_id(db: Session, task_id: int) -> Optional[Task]:
    return db.query(Task).filter(Task.id == task_id).first()


def update_task(db: Session, task: Task, data: TaskUpdate) -> Task:
    updated = False
    if data.title is not None:
        task.title = data.title
        updated = True
    if data.description is not None:
        task.description = data.description
        updated = True
    if data.status is not None:
        task.status = data.status
        updated = True
    if updated:
        db.commit()
        db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
