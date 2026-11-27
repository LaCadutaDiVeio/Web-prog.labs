
from app.repositories.tasks import TaskRepository
from app.schemas.tasks import TaskRead


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def get_all(self) -> list[TaskRead]:
        return [self._to_schema(row) for row in self.repository.get_all()]

    def get_by_id(self, task_id: str) -> TaskRead | None:
        key, separator, number = task_id.rpartition("-")

        if not key or not separator or not number.isdecimal():
            return None

        row = self.repository.get_by_key_and_number(key, int(number))
        return self._to_schema(row) if row is not None else None

    @staticmethod
    def _to_schema(row) -> TaskRead:
        task, project_key, username = row

        return TaskRead(
            id=f"{project_key}-{task.number}",
            title=task.title,
            status=task.status,
            assignee=username or "Не назначен",
        )
