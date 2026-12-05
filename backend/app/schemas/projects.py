from datetime import datetime

from pydantic import BaseModel


class ProjectCreate(BaseModel):
    name: str
    description: str | None = None


class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


class Read(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime
    created_by: int | None
