from sqlalchemy.orm import Session

from app.models.device import Device

from typing import Optional

from app.schemas.devices import DeviceCreate, DeviceUpdate

from app.core.errors import NotFound

def list_devices(project_id: Optional[int], db: Session):
    q = db.query(Device)
    if project_id is not None:
        q = q.filter(Device.project_id == project_id)
    return q.all()

def get_device(device_id: int, db: Session):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise NotFound("Device not found")
    return d

def create_device(data: DeviceCreate, db: Session):
    d = Device(**data.model_dump())
    db.add(d)
    db.commit()
    db.refresh(d)
    return d

def update_device(device_id: int, data: DeviceUpdate, db: Session):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise NotFound("Device not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(d, key, value)
    db.commit()
    db.refresh(d)
    return d

def delete_device(device_id: int, db: Session):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise NotFound("Device not found")
    db.delete(d)
    db.commit()
    return {"ok": True}
