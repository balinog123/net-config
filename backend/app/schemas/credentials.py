from pydantic import BaseModel

from app.schemas.common import PatchModel, Text


class CredentialCreate(BaseModel):
    name: Text(100)
    username: Text(100)
    password: str | None = None
    enable_password: str | None = None
    private_key: str | None = None


class CredentialUpdate(PatchModel):
    required = frozenset({"name", "username"})

    name: Text(100) | None = None
    username: Text(100) | None = None
    password: str | None = None
    enable_password: str | None = None
    private_key: str | None = None


class Read(BaseModel):
    id: int
    name: str
    username: str
