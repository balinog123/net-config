from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.models.credential import Credential
from app.models.device import Device
from app.models.project import Project
from app.models.proxy import Proxy
from app.schemas.devices import DeviceCreate, DeviceUpdate
from app.services.common import apply_changes, check_references


def _check(db: Session, fields: dict) -> None:
    check_references(
        db,
        {
            (Credential, "Credential"): fields.get("credential_id"),
            (Project, "Project"): fields.get("project_id"),
            (Proxy, "Proxy"): fields.get("proxy_id"),
        },
    )


def list_devices(project_id: int | None, db: Session, limit: int, offset: int):
    q = db.query(Device)
    if project_id is not None:
        q = q.filter(Device.project_id == project_id)
    return q.order_by(Device.id).limit(limit).offset(offset).all()


def get_device(device_id: int, db: Session):
    return get_or_404(db, Device, device_id, "Device")


def create_device(data: DeviceCreate, db: Session):
    fields = data.model_dump()
    _check(db, fields)
    d = Device(**fields)
    db.add(d)
    db.commit()
    db.refresh(d)
    return d


def update_device(device_id: int, data: DeviceUpdate, db: Session):
    d = get_device(device_id, db)
    changes = data.changes()
    _check(db, changes)
    apply_changes(d, changes)
    db.commit()
    db.refresh(d)
    return d


def delete_device(device_id: int, db: Session):
    db.delete(get_device(device_id, db))
    db.commit()
