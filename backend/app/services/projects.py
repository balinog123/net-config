from sqlalchemy.orm import Session

from app.core.errors import NotFound
from app.models.project import Project
from app.schemas.projects import ProjectCreate, ProjectUpdate


def list_projects(db: Session):
    return db.query(Project).all()


def get_project(project_id: int, db: Session):
    p = db.query(Project).filter(Project.id == project_id).first()
    if not p:
        raise NotFound("Project not found")
    return p


def create_project(data: ProjectCreate, db: Session, current_user):
    p = Project(**data.model_dump(), created_by=current_user.id)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p


def update_project(project_id: int, data: ProjectUpdate, db: Session):
    p = db.query(Project).filter(Project.id == project_id).first()
    if not p:
        raise NotFound("Project not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(p, key, value)
    db.commit()
    db.refresh(p)
    return p


def delete_project(project_id: int, db: Session):
    p = db.query(Project).filter(Project.id == project_id).first()
    if not p:
        raise NotFound("Project not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
