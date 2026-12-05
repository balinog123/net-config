from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.templates import Read, TemplateCreate, TemplateUpdate
from app.services import templates

router = APIRouter(prefix="/templates", tags=["templates"])


@router.get("/", response_model=list[Read])
def list_templates(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return templates.list_templates(db)


@router.get("/{template_id}", response_model=Read)
def get_template(
    template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return templates.get_template(template_id, db)


@router.post("/", response_model=Read)
def create_template(
    data: TemplateCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return templates.create_template(data, db, current_user)


@router.patch("/{template_id}", response_model=Read)
def update_template(
    template_id: int,
    data: TemplateUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return templates.update_template(template_id, data, db)


@router.delete("/{template_id}")
def delete_template(
    template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return templates.delete_template(template_id, db)
