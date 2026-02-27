from app.repository.task_repository import repository
from app.model.task import Task
from typing import List, Optional

class TaskService:
    # metodos backlog
    def add_to_backlog(self, title: str) -> Task:
        new_task = Task(title=title)
        repository.backlog.insert(new_task)
        return new_task

    def get_backlog(self) -> List[Task]:
        return repository.backlog.list_all()

    def remove_from_backlog(self, task_id: str) -> bool:
        return repository.backlog.delete_by_id(task_id)

    # metodos undo
    def push_to_undo(self, task_id: str) -> Optional[Task]:
        task = repository.backlog.find_by_id(task_id)
        if task:
            repository.undo_stack.push(task)
            return task
        return None

    def pop_from_undo(self) -> Optional[Task]:
        return repository.undo_stack.pop()

    def peek_undo(self) -> Optional[Task]:
        return repository.undo_stack.peek()

    # metodos queue
    def enqueue_task(self, task_id: str) -> Optional[Task]:
        task = repository.backlog.find_by_id(task_id)
        if task:
            repository.processing_queue.enqueue(task)
            return task
        return None

    def dequeue_task(self) -> Optional[Task]:
        return repository.processing_queue.dequeue()

    def peek_queue(self) -> Optional[Task]:
        return repository.processing_queue.peek()
