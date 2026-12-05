from pydantic import BaseModel, Field

from app.schemas.common import DeviceType, PatchModel, Text, UTCDateTime


class TemplateCreate(BaseModel):
    name: Text(100)
    content: str = Field(min_length=1)
    device_type: DeviceType | None = None
    project_id: int | None = None


class TemplateUpdate(PatchModel):
    required = frozenset({"name", "content"})

    name: Text(100) | None = None
    content: str | None = Field(default=None, min_length=1)
    device_type: DeviceType | None = None
    project_id: int | None = None


class Read(BaseModel):
    id: int
    name: str
    content: str
    device_type: str | None
    created_at: UTCDateTime
    created_by: int | None
    project_id: int | None
