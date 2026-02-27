from typing import Optional, List
from app.model.task import Task

class Queue:
    def __init__(self):
        self._items: List[Task] = []

    def enqueue(self, task: Task):
        self._items.append(task)

    def dequeue(self) -> Optional[Task]:
        if not self.is_empty():
            return self._items.pop(0)
        return None

    def peek(self) -> Optional[Task]:
        if not self.is_empty():
            return self._items[0]
        return None

    def is_empty(self) -> bool:
        return len(self._items) == 0
