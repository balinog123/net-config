from pydantic import BaseModel

from app.schemas.common import PatchModel, Text, UTCDateTime


class ProjectCreate(BaseModel):
    name: Text(100)
    description: Text(255, min_length=0) | None = None


class ProjectUpdate(PatchModel):
    required = frozenset({"name"})

    name: Text(100) | None = None
    description: Text(255, min_length=0) | None = None


class Read(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: UTCDateTime
    created_by: int | None
