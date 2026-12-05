from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import Page, paginate, require_admin
from app.schemas.users import Read, UserCreate, UserUpdate
from app.services import users

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[Read])
def list_users(
    page: Page = Depends(paginate),
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return users.list_users(db, page.limit, page.offset)


@router.post("/", response_model=Read, status_code=status.HTTP_201_CREATED)
def create_user(
    data: UserCreate, db: Session = Depends(get_db), current_user=Depends(require_admin)
):
    return users.create_user(data, db)


@router.patch("/{user_id}", response_model=Read)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return users.update_user(user_id, data, db)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user=Depends(require_admin)):
    users.delete_user(user_id, db, current_user)
