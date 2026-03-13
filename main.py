from fastapi import FastAPI
from app.infrastructure.redis_repository import RedisTaskRepository
from app.use_cases.task_service import TaskService

app = FastAPI()
repo = RedisTaskRepository()
service = TaskService(repo)

@app.post("/tasks/")
def add_task(id: str, title: str):
    return service.create_task(id, title)

@app.get("/tasks/{task_id}")
def read_task(task_id: str):
    return service.get_task(task_id)