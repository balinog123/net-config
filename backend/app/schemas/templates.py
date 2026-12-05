from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class TemplateCreate(BaseModel):
    name: str
    content: str
    device_type: Optional[str] = None

class TemplateUpdate(BaseModel):
    name: Optional[str] = None
    content: Optional[str] = None
    device_type: Optional[str] = None

class Read(BaseModel):
    id: int
    name: str
    content: str
    device_type: str|None
    created_at: datetime
    created_by: int|None
    project_id: int|None
