from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.models.project import Project
from app.schemas.projects import ProjectCreate, ProjectUpdate
from app.services.common import apply_changes


def list_projects(db: Session, limit: int, offset: int):
    return db.query(Project).order_by(Project.id).limit(limit).offset(offset).all()


def get_project(project_id: int, db: Session):
    return get_or_404(db, Project, project_id, "Project")


def create_project(data: ProjectCreate, db: Session, current_user):
    p = Project(**data.model_dump(), created_by=current_user.id)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p


def update_project(project_id: int, data: ProjectUpdate, db: Session):
    p = get_project(project_id, db)
    apply_changes(p, data.changes())
    db.commit()
    db.refresh(p)
    return p


def delete_project(project_id: int, db: Session):
    # Devices, templates and history in the project keep existing without a project.
    db.delete(get_project(project_id, db))
    db.commit()
