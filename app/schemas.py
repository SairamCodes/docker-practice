"""Pydantic schemas for request validation and response serialization."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class TaskBase(BaseModel):
    """Shared task fields."""

    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(
        default=None, description="Optional task description"
    )


class TaskCreate(TaskBase):
    """Schema for creating a new task."""

    completed: bool = Field(default=False, description="Task completion status")


class TaskUpdate(BaseModel):
    """Schema for updating an existing task (supports partial or full updates)."""

    title: Optional[str] = Field(
        default=None, min_length=1, max_length=200, description="Updated task title"
    )
    description: Optional[str] = Field(
        default=None, description="Updated task description"
    )
    completed: Optional[bool] = Field(
        default=None, description="Updated completion status"
    )


class TaskResponse(TaskBase):
    """Schema returned in API responses."""

    id: int
    completed: bool
    created_at: datetime

    # Enable reading attributes directly from SQLAlchemy ORM objects
    model_config = ConfigDict(from_attributes=True)
