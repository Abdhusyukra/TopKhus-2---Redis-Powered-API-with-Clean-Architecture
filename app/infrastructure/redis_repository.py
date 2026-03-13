import redis
import json
from app.domain.task import Task
from app.interfaces.task_repository import TaskRepository

class RedisTaskRepository(TaskRepository):
    def __init__(self):
        self.client = redis.Redis(host='localhost', port=6379, decode_responses=True)

    def save(self, task: Task):
        self.client.set(f"task:{task.id}", task.json())

    def get(self, task_id: str) -> Task:
        data = self.client.get(f"task:{task_id}")
        return Task(**json.loads(data)) if data else None