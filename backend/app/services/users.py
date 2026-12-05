from sqlalchemy.orm import Session

from app.core.errors import NotFound, ServiceError
from app.core.security import hash_password
from app.models.user import User
from app.schemas.users import UserCreate, UserUpdate


def list_users(db: Session):
    return [
        {"id": u.id, "username": u.username, "email": u.email, "role": u.role}
        for u in db.query(User).all()
    ]


def create_user(data: UserCreate, db: Session):
    existing = db.query(User).filter(User.username == data.username).first()
    if existing:
        raise ServiceError("Username already exists")
    user = User(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "username": user.username, "email": user.email, "role": user.role}


def update_user(user_id: int, data: UserUpdate, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFound("User not found")
    if data.email:
        user.email = data.email
    if data.password:
        user.hashed_password = hash_password(data.password)
    if data.role:
        user.role = data.role
    db.commit()
    db.refresh(user)
    return {"id": user.id, "username": user.username, "email": user.email, "role": user.role}


def delete_user(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFound("User not found")
    db.delete(user)
    db.commit()
    return {"ok": True}
