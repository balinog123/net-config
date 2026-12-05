from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.projects import ProjectCreate, ProjectUpdate, Read
from app.services import projects

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/", response_model=list[Read])
def list_projects(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return projects.list_projects(db)


@router.get("/{project_id}", response_model=Read)
def get_project(
    project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return projects.get_project(project_id, db)


@router.post("/", response_model=Read)
def create_project(
    data: ProjectCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return projects.create_project(data, db, current_user)


@router.patch("/{project_id}", response_model=Read)
def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return projects.update_project(project_id, data, db)


@router.delete("/{project_id}")
def delete_project(
    project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return projects.delete_project(project_id, db)
