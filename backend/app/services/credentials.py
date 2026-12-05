from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.core.security import encrypt
from app.models.credential import Credential
from app.models.device import Device
from app.schemas.credentials import CredentialCreate, CredentialUpdate
from app.services.common import apply_changes, ensure_unused

SECRET_FIELDS = ("password", "enable_password", "private_key")


def list_credentials(db: Session, limit: int, offset: int):
    return db.query(Credential).order_by(Credential.id).limit(limit).offset(offset).all()


def get_credential(credential_id: int, db: Session):
    return get_or_404(db, Credential, credential_id, "Credential")


def _encrypted(changes: dict) -> dict:
    # Secrets are stored encrypted; an empty or null secret clears the field.
    return {
        key: (encrypt(value) if value else None) if key in SECRET_FIELDS else value
        for key, value in changes.items()
    }


def create_credential(data: CredentialCreate, db: Session):
    c = Credential(**_encrypted(data.model_dump()))
    db.add(c)
    db.commit()
    db.refresh(c)
    return c


def update_credential(credential_id: int, data: CredentialUpdate, db: Session):
    c = get_credential(credential_id, db)
    apply_changes(c, _encrypted(data.changes()))
    db.commit()
    db.refresh(c)
    return c


def delete_credential(credential_id: int, db: Session):
    c = get_credential(credential_id, db)
    ensure_unused(db, Device.credential_id, c.id, "Credential is assigned to devices")
    db.delete(c)
    db.commit()
