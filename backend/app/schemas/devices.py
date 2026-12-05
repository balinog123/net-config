from datetime import datetime

from pydantic import BaseModel


class DeviceCreate(BaseModel):
    hostname: str
    host: str
    port: int = 22
    device_type: str
    description: str | None = None
    credential_id: int | None = None
    project_id: int | None = None
    proxy_id: int | None = None


class DeviceUpdate(BaseModel):
    hostname: str | None = None
    host: str | None = None
    port: int | None = None
    device_type: str | None = None
    description: str | None = None
    credential_id: int | None = None
    project_id: int | None = None
    proxy_id: int | None = None


class Read(BaseModel):
    id: int
    hostname: str
    host: str
    port: int | None
    device_type: str
    description: str | None
    created_at: datetime
    credential_id: int | None
    project_id: int | None
    proxy_id: int | None
