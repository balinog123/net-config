from pydantic import BaseModel


class CredentialCreate(BaseModel):
    name: str
    username: str
    password: str | None = None
    enable_password: str | None = None
    private_key: str | None = None


class CredentialUpdate(BaseModel):
    name: str | None = None
    username: str | None = None
    password: str | None = None
    enable_password: str | None = None
    private_key: str | None = None


class Read(BaseModel):
    id: int
    name: str
    username: str
