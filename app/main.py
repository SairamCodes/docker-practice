"""Main FastAPI application and REST API endpoints."""

from contextlib import asynccontextmanager
import os
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import Base, engine, get_db

# Application metadata configurable via environment variables
APP_NAME = os.getenv("APP_NAME", "Task Manager API")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database tables when the application starts."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="A beginner-friendly Task Manager REST API built with FastAPI and SQLite.",
    lifespan=lifespan,
)


@app.get("/", tags=["Health"])
def read_root():
    """Welcome message and API status check."""
    return {
        "message": f"Welcome to {APP_NAME}",
        "status": "running",
        "version": APP_VERSION,
    }


@app.get("/tasks", response_model=list[schemas.TaskResponse], tags=["Tasks"])
def get_tasks(db: Session = Depends(get_db)):
    """Retrieve all tasks."""
    return db.query(models.Task).all()


@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse, tags=["Tasks"])
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Retrieve a single task by its ID."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return task


@app.post(
    "/tasks",
    response_model=schemas.TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
)
def create_task(task_data: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    new_task = models.Task(
        title=task_data.title,
        description=task_data.description,
        completed=task_data.completed,
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse, tags=["Tasks"])
def update_task(
    task_id: int, task_data: schemas.TaskUpdate, db: Session = Depends(get_db)
):
    """Update an existing task by its ID."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    # Apply only the fields provided in the request
    update_fields = task_data.model_dump(exclude_unset=True)
    for field, value in update_fields.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK, tags=["Tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task by its ID."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    db.delete(task)
    db.commit()
    return {"message": f"Task with id {task_id} deleted successfully"}
