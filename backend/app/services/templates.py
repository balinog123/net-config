from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.models.project import Project
from app.models.template import Template
from app.schemas.templates import TemplateCreate, TemplateUpdate
from app.services.common import apply_changes, check_references


def list_templates(db: Session, limit: int, offset: int):
    return db.query(Template).order_by(Template.id).limit(limit).offset(offset).all()


def get_template(template_id: int, db: Session):
    return get_or_404(db, Template, template_id, "Template")


def create_template(data: TemplateCreate, db: Session, current_user):
    check_references(db, {(Project, "Project"): data.project_id})
    t = Template(**data.model_dump(), created_by=current_user.id)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t


def update_template(template_id: int, data: TemplateUpdate, db: Session):
    t = get_template(template_id, db)
    changes = data.changes()
    check_references(db, {(Project, "Project"): changes.get("project_id")})
    apply_changes(t, changes)
    db.commit()
    db.refresh(t)
    return t


def delete_template(template_id: int, db: Session):
    # History rows that used the template keep the configuration that was sent.
    db.delete(get_template(template_id, db))
    db.commit()
