from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.deploy_history import DeployHistory
from app.routers.auth import get_current_user

router = APIRouter(prefix="/history", tags=["history"])

@router.get("/")
def list_history(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(DeployHistory).order_by(DeployHistory.created_at.desc()).all()

@router.get("/{history_id}")
def get_history(history_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(DeployHistory).filter(DeployHistory.id == history_id).first()