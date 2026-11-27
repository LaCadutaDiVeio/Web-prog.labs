from pydantic import BaseModel


class TaskRead(BaseModel):
    id: str
    title: str
    status: str
    assignee: str