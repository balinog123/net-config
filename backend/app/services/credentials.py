from sqlalchemy.orm import Session

from app.core.errors import NotFound
from app.core.security import encrypt
from app.models.credential import Credential
from app.schemas.credentials import CredentialCreate, CredentialUpdate


def list_credentials(db: Session):
    creds = db.query(Credential).all()
    return [{"id": c.id, "name": c.name, "username": c.username} for c in creds]


def get_credential(credential_id: int, db: Session):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise NotFound("Credential not found")
    return {"id": c.id, "name": c.name, "username": c.username}


def create_credential(data: CredentialCreate, db: Session):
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


def update_credential(credential_id: int, data: CredentialUpdate, db: Session):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise NotFound("Credential not found")
    if data.name:
        c.name = data.name
    if data.username:
        c.username = data.username
    if data.password:
        c.password = encrypt(data.password)
    if data.enable_password:
        c.enable_password = encrypt(data.enable_password)
    if data.private_key:
        c.private_key = encrypt(data.private_key)
    db.commit()
    db.refresh(c)
    return {"id": c.id, "name": c.name, "username": c.username}


def delete_credential(credential_id: int, db: Session):
    c = db.query(Credential).filter(Credential.id == credential_id).first()
    if not c:
        raise NotFound("Credential not found")
    db.delete(c)
    db.commit()
    return {"ok": True}
