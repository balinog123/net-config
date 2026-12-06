from dataclasses import dataclass

from fastapi import Depends, HTTPException, Query
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.user import User
from app.services.auth import current_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return current_user(db, token)


def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return user


@dataclass
class Page:
    limit: int
    offset: int


def paginate(limit: int = Query(100, ge=1, le=500), offset: int = Query(0, ge=0)) -> Page:
    return Page(limit=limit, offset=offset)
