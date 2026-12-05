from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.device import Device
from app.routers.auth import get_current_user
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/devices", tags=["devices"])

class DeviceCreate(BaseModel):
    hostname: str
    host: str
    port: int = 22
    device_type: str
    description: Optional[str] = None
    credential_id: Optional[int] = None
    project_id: Optional[int] = None
    proxy_id: Optional[int] = None

class DeviceUpdate(BaseModel):
    hostname: Optional[str] = None
    host: Optional[str] = None
    port: Optional[int] = None
    device_type: Optional[str] = None
    description: Optional[str] = None
    credential_id: Optional[int] = None
    project_id: Optional[int] = None
    proxy_id: Optional[int] = None

@router.get("/")
def list_devices(project_id: Optional[int] = None, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    q = db.query(Device)
    if project_id is not None:
        q = q.filter(Device.project_id == project_id)
    return q.all()

@router.get("/{device_id}")
def get_device(device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="Device not found")
    return d

@router.post("/")
def create_device(data: DeviceCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    d = Device(**data.model_dump())
    db.add(d)
    db.commit()
    db.refresh(d)
    return d

@router.patch("/{device_id}")
def update_device(device_id: int, data: DeviceUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="Device not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(d, key, value)
    db.commit()
    db.refresh(d)
    return d

@router.delete("/{device_id}")
def delete_device(device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="Device not found")
    db.delete(d)
    db.commit()
    return {"ok": True}
