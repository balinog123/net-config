from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.template import Template
from app.routers.auth import get_current_user
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/templates", tags=["templates"])

class TemplateCreate(BaseModel):
    name: str
    content: str
    device_type: Optional[str] = None

class TemplateUpdate(BaseModel):
    name: Optional[str] = None
    content: Optional[str] = None
    device_type: Optional[str] = None

@router.get("/")
def list_templates(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(Template).all()

@router.get("/{template_id}")
def get_template(template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise HTTPException(status_code=404, detail="Template not found")
    return t

@router.post("/")
def create_template(data: TemplateCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    t = Template(**data.model_dump(), created_by=current_user.id)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

@router.patch("/{template_id}")
def update_template(template_id: int, data: TemplateUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise HTTPException(status_code=404, detail="Template not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(t, key, value)
    db.commit()
    db.refresh(t)
    return t

@router.delete("/{template_id}")
def delete_template(template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise HTTPException(status_code=404, detail="Template not found")
    db.delete(t)
    db.commit()
    return {"ok": True}