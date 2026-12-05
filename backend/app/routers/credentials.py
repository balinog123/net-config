from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.credential import Credential
from app.routers.auth import get_current_user
from app.core.security import encrypt, decrypt
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/credentials", tags=["credentials"])

class CredentialCreate(BaseModel):
    name: str
    username: str
    password: Optional[str] = None
    enable_password: Optional[str] = None
    private_key: Optional[str] = None

class CredentialUpdate(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    enable_password: Optional[str] = None
    private_key: Optional[str] = None

@router.get("/")
def list_credentials(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    creds = db.query(Credential).all()
    return [{"id": c.id, "name": c.name, "username": c.username} for c in creds]

@router.get("/{credential_id}")
def get_credential(credential_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Credential not found")
    return {"id": c.id, "name": c.name, "username": c.username}

@router.post("/")
def create_credential(data: CredentialCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    c = Credential(
        name=data.name,
        username=data.username,
        password=encrypt(data.password) if data.password else None,
        enable_password=encrypt(data.enable_password) if data.enable_password else None,
        private_key=encrypt(data.private_key) if data.private_key else None,
    )
    db.add(c)
    db.commit()
    db.refresh(c)
    return {"id": c.id, "name": c.name, "username": c.username}

@router.patch("/{credential_id}")
def update_credential(credential_id: int, data: CredentialUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Credential not found")
    if data.name: c.name = data.name
    if data.username: c.username = data.username
    if data.password: c.password = encrypt(data.password)
    if data.enable_password: c.enable_password = encrypt(data.enable_password)
    if data.private_key: c.private_key = encrypt(data.private_key)
    db.commit()
    db.refresh(c)
    return {"id": c.id, "name": c.name, "username": c.username}

@router.delete("/{credential_id}")
def delete_credential(credential_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Credential not found")
    db.delete(c)
    db.commit()
    return {"ok": True}