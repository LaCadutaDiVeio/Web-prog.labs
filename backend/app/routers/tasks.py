
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.tasks import TaskRepository
from app.schemas.tasks import TaskRead
from app.services.tasks import TaskService


router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_task_service(session: Session = Depends(get_db)) -> TaskService:
    return TaskService(TaskRepository(session))


@router.get("", response_model=list[TaskRead])
def get_tasks(service: TaskService = Depends(get_task_service)):
    return service.get_all()


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: str, service: TaskService = Depends(get_task_service)):
    task = service.get_by_id(task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task
