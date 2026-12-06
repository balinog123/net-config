from pydantic import BaseModel

from app.schemas.common import UTCDateTime


class Read(BaseModel):
    id: int
    config_sent: str | None
    status: str
    log: str | None
    created_at: UTCDateTime
    device_id: int | None
    user_id: int | None
    template_id: int | None
    project_id: int | None
