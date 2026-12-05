from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings
from app.core.errors import NotFound

# Run every session in UTC so server-side NOW() defaults store UTC timestamps.
engine = create_engine(
    settings.database_url, connect_args={"init_command": "SET time_zone = '+00:00'"}
)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_or_404[M](db: Session, model: type[M], object_id: int, label: str) -> M:
    obj = db.get(model, object_id)
    if obj is None:
        raise NotFound(f"{label} not found")
    return obj
