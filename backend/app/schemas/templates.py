from datetime import datetime

from pydantic import BaseModel


class TemplateCreate(BaseModel):
    name: str
    content: str
    device_type: str | None = None


class TemplateUpdate(BaseModel):
    name: str | None = None
    content: str | None = None
    device_type: str | None = None


class Read(BaseModel):
    id: int
    name: str
    content: str
    device_type: str | None
    created_at: datetime
    created_by: int | None
    project_id: int | None
