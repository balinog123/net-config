from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.credentials import CredentialCreate, CredentialUpdate, Read
from app.services import credentials

router = APIRouter(prefix="/credentials", tags=["credentials"])


@router.get("/", response_model=list[Read])
def list_credentials(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return credentials.list_credentials(db)


@router.get("/{credential_id}", response_model=Read)
def get_credential(
    credential_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return credentials.get_credential(credential_id, db)


@router.post("/", response_model=Read)
def create_credential(
    data: CredentialCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return credentials.create_credential(data, db)


@router.patch("/{credential_id}", response_model=Read)
def update_credential(
    credential_id: int,
    data: CredentialUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return credentials.update_credential(credential_id, data, db)


@router.delete("/{credential_id}")
def delete_credential(
    credential_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return credentials.delete_credential(credential_id, db)
