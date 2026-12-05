from typing import Literal

from pydantic import BaseModel

from app.schemas.common import Email, Password, PatchModel, Text

Role = Literal["admin", "user"]


class UserCreate(BaseModel):
    username: Text(50)
    email: Email
    password: Password
    role: Role = "user"


class UserUpdate(PatchModel):
    required = frozenset({"email", "password", "role"})

    email: Email | None = None
    password: Password | None = None
    role: Role | None = None


class Read(BaseModel):
    id: int
    username: str
    email: str
    role: str | None
