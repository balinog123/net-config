from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str


class PublicUser(BaseModel):
    id: int
    username: str
    email: str
    role: str | None
