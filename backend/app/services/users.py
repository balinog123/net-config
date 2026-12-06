from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.core.errors import Conflict
from app.core.security import hash_password
from app.models.user import User
from app.schemas.users import UserCreate, UserUpdate


def list_users(db: Session, limit: int, offset: int):
    return db.query(User).order_by(User.id).limit(limit).offset(offset).all()


def _ensure_email_free(db: Session, email: str, user_id: int | None = None) -> None:
    owner = db.query(User).filter(User.email == email).first()
    if owner and owner.id != user_id:
        raise Conflict("Email already in use")


def _ensure_other_admin(db: Session, user: User) -> None:
    admins = db.scalar(select(func.count()).where(User.role == "admin", User.id != user.id))
    if user.role == "admin" and not admins:
        raise Conflict("At least one admin must remain")


def create_user(data: UserCreate, db: Session):
    if db.query(User).filter(User.username == data.username).first():
        raise Conflict("Username already exists")
    _ensure_email_free(db, data.email)
    user = User(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(user_id: int, data: UserUpdate, db: Session):
    user = get_or_404(db, User, user_id, "User")
    changes = data.changes()
    if "email" in changes:
        _ensure_email_free(db, changes["email"], user.id)
    if changes.get("role", "admin") != "admin":
        _ensure_other_admin(db, user)
    if "password" in changes:
        user.hashed_password = hash_password(changes.pop("password"))
    for key, value in changes.items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user


def delete_user(user_id: int, db: Session, current_user: User):
    user = get_or_404(db, User, user_id, "User")
    if user.id == current_user.id:
        raise Conflict("You cannot delete your own account")
    _ensure_other_admin(db, user)
    db.delete(user)
    db.commit()
