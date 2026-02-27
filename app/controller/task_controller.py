from fastapi import APIRouter, HTTPException, status
from app.service.task_service import TaskService
from app.model.task import Task
from pydantic import BaseModel
from typing import List

router = APIRouter()
service = TaskService()

class TaskCreate(BaseModel):
    title: str

class TaskIdRequest(BaseModel):
    id: str

# --- Backlog Endpoints ---
@router.post("/backlog/tasks", status_code=status.HTTP_201_CREATED, response_model=Task)
def create_task(task_in: TaskCreate):
    return service.add_to_backlog(task_in.title)

@router.get("/backlog/tasks", response_model=List[Task])
def get_tasks():
    return service.get_backlog()

@router.delete("/backlog/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    success = service.remove_from_backlog(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found in backlog")
    return None

# --- Undo Endpoints ---
@router.post("/undo", status_code=status.HTTP_201_CREATED, response_model=Task)
def push_undo(request: TaskIdRequest):
    task = service.push_to_undo(request.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found to push to undo")
    return task

@router.get("/undo/peek", response_model=Task)
def peek_undo():
    task = service.peek_undo()
    if not task:
        raise HTTPException(status_code=404, detail="Undo stack is empty")
    return task

@router.delete("/undo", status_code=status.HTTP_204_NO_CONTENT)
def pop_undo():
    task = service.pop_from_undo()
    if not task:
        raise HTTPException(status_code=404, detail="Undo stack is empty")
    return None

# --- Queue Endpoints ---
@router.post("/queue", status_code=status.HTTP_201_CREATED, response_model=Task)
def enqueue_task(request: TaskIdRequest):
    task = service.enqueue_task(request.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found to enqueue")
    return task

@router.get("/queue/next", response_model=Task)
def peek_queue():
    task = service.peek_queue()
    if not task:
        raise HTTPException(status_code=404, detail="Queue is empty")
    return task

@router.delete("/queue", status_code=status.HTTP_204_NO_CONTENT)
def dequeue_task():
    task = service.dequeue_task()
    if not task:
        raise HTTPException(status_code=404, detail="Queue is empty")
    return None
