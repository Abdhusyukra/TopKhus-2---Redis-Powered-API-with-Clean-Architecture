from abc import ABC, abstractmethod
from app.domain.task import Task

class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task): pass

    @abstractmethod
    def get(self, task_id: str) -> Task: pass