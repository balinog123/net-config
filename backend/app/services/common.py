from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.core.errors import Conflict


def check_references(db: Session, refs: dict) -> None:
    """Raise NotFound for any referenced ID that does not exist.

    ``refs`` maps (model, label) to an ID; None IDs are skipped.
    """
    for (model, label), object_id in refs.items():
        if object_id is not None:
            get_or_404(db, model, object_id, label)


def ensure_unused(db: Session, column, object_id: int, message: str) -> None:
    count = db.scalar(select(func.count()).where(column == object_id))
    if count:
        raise Conflict(f"{message} ({count} device{'s' if count != 1 else ''})")


def apply_changes(obj, changes: dict) -> None:
    for key, value in changes.items():
        setattr(obj, key, value)
