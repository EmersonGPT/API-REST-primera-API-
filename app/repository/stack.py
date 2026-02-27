from typing import Optional, List
from app.model.task import Task

class Stack:
    def __init__(self):
        self._items: List[Task] = []

    def push(self, task: Task):
        self._items.append(task)

    def pop(self) -> Optional[Task]:
        if not self.is_empty():
            return self._items.pop()
        return None

    def peek(self) -> Optional[Task]:
        if not self.is_empty():
            return self._items[-1]
        return None

    def is_empty(self) -> bool:
        return len(self._items) == 0
