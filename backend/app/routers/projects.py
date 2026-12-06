from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import Page, get_current_user, paginate
from app.schemas.projects import ProjectCreate, ProjectUpdate, Read
from app.services import projects

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/", response_model=list[Read])
def list_projects(
    page: Page = Depends(paginate),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return projects.list_projects(db, page.limit, page.offset)


@router.get("/{project_id}", response_model=Read)
def get_project(
    project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return projects.get_project(project_id, db)


@router.post("/", response_model=Read, status_code=status.HTTP_201_CREATED)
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


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    projects.delete_project(project_id, db)
