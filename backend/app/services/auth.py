from sqlalchemy.orm import Session

from app.core.errors import Unauthorized
from app.core.security import create_access_token, decode_access_token, verify_password
from app.models.user import User


def login(db: Session, username: str, password: str):
    user = db.query(User).filter_by(username=username).first()
    if not user or not verify_password(password, user.hashed_password):
        raise Unauthorized("Invalid credentials")
    return {
        "access_token": create_access_token({"sub": str(user.id), "role": user.role}),
        "token_type": "bearer",
    }


def current_user(db: Session, token: str):
    payload = decode_access_token(token)
    if not payload:
        raise Unauthorized("Invalid token")
    user = db.get(User, int(payload["sub"]))
    if not user:
        raise Unauthorized("User not found")
    return user
