from pydantic import BaseModel


class ProxyCreate(BaseModel):
    name: str
    host: str
    port: int = 1080
    type: str = "SOCKS5"
    username: str | None = None
    password: str | None = None
    description: str | None = None


class ProxyUpdate(BaseModel):
    name: str | None = None
    host: str | None = None
    port: int | None = None
    username: str | None = None
    password: str | None = None


class Read(BaseModel):
    id: int
    name: str
    host: str
    port: int | None
    username: str | None
