from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.models.deploy_history import DeployHistory


def list_history(db: Session, limit: int, offset: int):
    return (
        db.query(DeployHistory)
        .order_by(DeployHistory.created_at.desc(), DeployHistory.id.desc())
        .limit(limit)
        .offset(offset)
        .all()
    )


def get_history(history_id: int, db: Session):
    return get_or_404(db, DeployHistory, history_id, "History entry")
