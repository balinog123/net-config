from typing import Optional
from pydantic import BaseModel

class ProxyCreate(BaseModel):
    name: str
    host: str
    port: int = 1080
    type: str = "SOCKS5"
    username: Optional[str] = None
    password: Optional[str] = None
    description: Optional[str] = None

class ProxyUpdate(BaseModel):
    name: Optional[str] = None
    host: Optional[str] = None
    port: Optional[int] = None
    username: Optional[str] = None
    password: Optional[str] = None

class Read(BaseModel):
    id: int
    name: str
    host: str
    port: int|None
    username: str|None
