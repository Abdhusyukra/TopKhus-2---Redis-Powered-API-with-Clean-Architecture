from app.domain.task import Task
from app.interfaces.task_repository import TaskRepository

class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def create_task(self, id: str, title: str):
        task = Task(id=id, title=title)
        self.repo.save(task)
        return task

    def get_task(self, id: str):
        return self.repo.get(id)