# This file will define the FastAPI routes for the application.
from fastapi import APIRouter, Depends
from app.use_cases.task_service import TaskService
from app.infrastructure.redis_repository import RedisTaskRepository
import redis

router = APIRouter()

redis_client = redis.Redis()
repository = RedisTaskRepository(redis_client)
task_service = TaskService(repository)

@router.post("/tasks")
def create_task(id: int, name: str):
    task_service.create_task(id, name)
    return {"message": "Task created successfully"}

@router.put("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    task_service.complete_task(task_id)
    return {"message": "Task marked as complete"}