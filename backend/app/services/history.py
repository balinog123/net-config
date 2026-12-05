from sqlalchemy.orm import Session

from app.core.errors import NotFound
from app.models.deploy_history import DeployHistory


def list_history(db: Session):
    return db.query(DeployHistory).order_by(DeployHistory.created_at.desc()).all()


def get_history(history_id: int, db: Session):
    entry = db.get(DeployHistory, history_id)
    if entry is None:
        raise NotFound("History entry not found")
    return entry
