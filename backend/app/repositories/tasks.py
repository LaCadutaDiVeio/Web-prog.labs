
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Project, Task, User


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        stmt = (
            select(Task, Project.key, User.username)
            .join(Project, Task.project_id == Project.id)
            .outerjoin(User, Task.assignee_id == User.id)
            .order_by(Task.id)
        )
        return self.session.execute(stmt).all()

    def get_by_key_and_number(self, project_key: str, number: int):
        stmt = (
            select(Task, Project.key, User.username)
            .join(Project, Task.project_id == Project.id)
            .outerjoin(User, Task.assignee_id == User.id)
            .where(Project.key == project_key, Task.number == number)
        )
        return self.session.execute(stmt).one_or_none()
