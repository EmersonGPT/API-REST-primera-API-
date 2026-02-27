from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional

class Task(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str
    createdAt: datetime = Field(default_factory=datetime.now)
