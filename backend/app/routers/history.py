from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import Page, get_current_user, paginate
from app.schemas.history import Read
from app.services import history

router = APIRouter(prefix="/history", tags=["history"])


@router.get("/", response_model=list[Read])
def list_history(
    page: Page = Depends(paginate),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return history.list_history(db, page.limit, page.offset)


@router.get("/{history_id}", response_model=Read)
def get_history(
    history_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return history.get_history(history_id, db)
