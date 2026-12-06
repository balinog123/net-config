from typing import Literal

from pydantic import BaseModel

from app.schemas.common import PatchModel, Port, Text

ProxyType = Literal["SOCKS4", "SOCKS5", "HTTP"]


class ProxyCreate(BaseModel):
    name: Text(100)
    host: Text(100)
    port: Port = 1080
    type: ProxyType = "SOCKS5"
    username: Text(100) | None = None
    password: Text(255) | None = None
    description: Text(255, min_length=0) | None = None


class ProxyUpdate(PatchModel):
    required = frozenset({"name", "host", "port", "type"})

    name: Text(100) | None = None
    host: Text(100) | None = None
    port: Port | None = None
    type: ProxyType | None = None
    username: Text(100) | None = None
    password: Text(255) | None = None
    description: Text(255, min_length=0) | None = None


class Read(BaseModel):
    id: int
    name: str
    host: str
    port: int | None
    type: str | None
    username: str | None
    description: str | None
