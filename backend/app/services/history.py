from sqlalchemy.orm import Session

from app.models.deploy_history import DeployHistory



def list_history(db: Session):
    return db.query(DeployHistory).order_by(DeployHistory.created_at.desc()).all()

def get_history(history_id: int, db: Session):
    return db.query(DeployHistory).filter(DeployHistory.id == history_id).first()
