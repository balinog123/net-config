from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class DeviceCreate(BaseModel):
    hostname: str
    host: str
    port: int = 22
    device_type: str
    description: Optional[str] = None
    credential_id: Optional[int] = None
    project_id: Optional[int] = None
    proxy_id: Optional[int] = None

class DeviceUpdate(BaseModel):
    hostname: Optional[str] = None
    host: Optional[str] = None
    port: Optional[int] = None
    device_type: Optional[str] = None
    description: Optional[str] = None
    credential_id: Optional[int] = None
    project_id: Optional[int] = None
    proxy_id: Optional[int] = None

class Read(BaseModel):
    id: int
    hostname: str
    host: str
    port: int|None
    device_type: str
    description: str|None
    created_at: datetime
    credential_id: int|None
    project_id: int|None
    proxy_id: int|None
