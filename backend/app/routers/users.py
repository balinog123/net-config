from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import require_admin
from app.schemas.users import Read, UserCreate, UserUpdate
from app.services import users

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[Read])
def list_users(db: Session = Depends(get_db), current_user=Depends(require_admin)):
    return users.list_users(db)


@router.post("/", response_model=Read)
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


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), current_user=Depends(require_admin)):
    return users.delete_user(user_id, db)
