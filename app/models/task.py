import enum
from datetime import datetime

from sqlalchemy import Column, DateTime, Enum, Integer, String, func
from sqlalchemy.orm import validates

from app.database import Base


class TaskStatus(str, enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(120), nullable=False)
    description = Column(String(1000), nullable=True)
    status = Column(Enum(TaskStatus), nullable=False, default=TaskStatus.PENDING)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow, server_default=func.now())

    @validates("title")
    def validate_title(self, key, value):
        if not value or not value.strip():
            raise ValueError("title must not be empty")
        return value.strip()

    @validates("status")
    def validate_status(self, key, value):
        if isinstance(value, str):
            value = TaskStatus(value)
        if value not in TaskStatus:
            raise ValueError(f"invalid status: {value}")
        return value
