from app.core.config import settings
from app.core.db import SessionLocal
from app.core.security import hash_password
from app.models.user import User


def seed():
    if not settings.ADMIN_USERNAME or not settings.ADMIN_PASSWORD:
        raise ValueError("Set ADMIN_USERNAME and ADMIN_PASSWORD before running the seed")
    with SessionLocal.begin() as db:
        if db.query(User).filter_by(username=settings.ADMIN_USERNAME).first():
            return
        db.add(
            User(
                username=settings.ADMIN_USERNAME,
                email=settings.ADMIN_EMAIL,
                hashed_password=hash_password(settings.ADMIN_PASSWORD),
                role="admin",
            )
        )


if __name__ == "__main__":
    seed()
