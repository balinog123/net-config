from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role: str | None = "user"


class UserUpdate(BaseModel):
    email: str | None = None
    password: str | None = None
    role: str | None = None


class Read(BaseModel):
    id: int
    username: str
    email: str
    role: str | None
