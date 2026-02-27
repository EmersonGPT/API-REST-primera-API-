from app.repository.linked_list import LinkedList
from app.repository.stack import Stack
from app.repository.queue import Queue

class TaskRepository:
    def __init__(self):
        self.backlog = LinkedList()
        self.undo_stack = Stack()
        self.processing_queue = Queue()

# Instancia única para ser usada por el servicio 
repository = TaskRepository()
