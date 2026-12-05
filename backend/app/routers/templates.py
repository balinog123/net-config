from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import Page, get_current_user, paginate
from app.schemas.templates import Read, TemplateCreate, TemplateUpdate
from app.services import templates

router = APIRouter(prefix="/templates", tags=["templates"])


@router.get("/", response_model=list[Read])
def list_templates(
    page: Page = Depends(paginate),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return templates.list_templates(db, page.limit, page.offset)


@router.get("/{template_id}", response_model=Read)
def get_template(
    template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return templates.get_template(template_id, db)


@router.post("/", response_model=Read, status_code=status.HTTP_201_CREATED)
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


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_template(
    template_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    templates.delete_template(template_id, db)
