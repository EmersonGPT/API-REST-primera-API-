from typing import Optional, List
from app.model.task import Task

class Node:
    def __init__(self, task: Task):
        self.task = task
        self.next: Optional['Node'] = None

class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None

    def insert(self, task: Task):
        new_node = Node(task)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def list_all(self) -> List[Task]:
        tasks = []
        current = self.head
        while current:
            tasks.append(current.task)
            current = current.next
        return tasks

    def find_by_id(self, task_id) -> Optional[Task]:
        current = self.head
        while current:
            if str(current.task.id) == str(task_id):
                return current.task
            current = current.next
        return None

    def delete_by_id(self, task_id) -> bool:
        if not self.head:
            return False
        
        if str(self.head.task.id) == str(task_id):
            self.head = self.head.next
            return True
            
        current = self.head
        while current.next:
            if str(current.next.task.id) == str(task_id):
                current.next = current.next.next
                return True
            current = current.next
        return False
