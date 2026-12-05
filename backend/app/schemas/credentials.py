from typing import Optional
from pydantic import BaseModel

class CredentialCreate(BaseModel):
    name: str
    username: str
    password: Optional[str] = None
    enable_password: Optional[str] = None
    private_key: Optional[str] = None

class CredentialUpdate(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    enable_password: Optional[str] = None
    private_key: Optional[str] = None

class Read(BaseModel):
    id: int
    name: str
    username: str
