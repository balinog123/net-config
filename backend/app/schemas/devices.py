from pydantic import BaseModel

from app.schemas.common import DeviceType, PatchModel, Port, Text, UTCDateTime


class DeviceCreate(BaseModel):
    hostname: Text(100)
    host: Text(50)
    port: Port = 22
    device_type: DeviceType
    description: Text(255, min_length=0) | None = None
    credential_id: int | None = None
    project_id: int | None = None
    proxy_id: int | None = None


class DeviceUpdate(PatchModel):
    required = frozenset({"hostname", "host", "port", "device_type"})

    hostname: Text(100) | None = None
    host: Text(50) | None = None
    port: Port | None = None
    device_type: DeviceType | None = None
    description: Text(255, min_length=0) | None = None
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
    created_at: UTCDateTime
    credential_id: int | None
    project_id: int | None
    proxy_id: int | None
