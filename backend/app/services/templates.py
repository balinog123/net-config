from sqlalchemy.orm import Session

from app.core.errors import NotFound
from app.models.template import Template
from app.schemas.templates import TemplateCreate, TemplateUpdate


def list_templates(db: Session):
    return db.query(Template).all()


def get_template(template_id: int, db: Session):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise NotFound("Template not found")
    return t


def create_template(data: TemplateCreate, db: Session, current_user):
    t = Template(**data.model_dump(), created_by=current_user.id)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t


def update_template(template_id: int, data: TemplateUpdate, db: Session):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise NotFound("Template not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(t, key, value)
    db.commit()
    db.refresh(t)
    return t


def delete_template(template_id: int, db: Session):
    t = db.query(Template).filter(Template.id == template_id).first()
    if not t:
        raise NotFound("Template not found")
    db.delete(t)
    db.commit()
    return {"ok": True}
