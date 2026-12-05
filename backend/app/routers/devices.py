from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.devices import DeviceCreate, DeviceUpdate, Read
from app.services import devices

router = APIRouter(prefix="/devices", tags=["devices"])


@router.get("/", response_model=list[Read])
def list_devices(
    project_id: int | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return devices.list_devices(project_id, db)


@router.get("/{device_id}", response_model=Read)
def get_device(
    device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return devices.get_device(device_id, db)


@router.post("/", response_model=Read)
def create_device(
    data: DeviceCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return devices.create_device(data, db)


@router.patch("/{device_id}", response_model=Read)
def update_device(
    device_id: int,
    data: DeviceUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return devices.update_device(device_id, data, db)


@router.delete("/{device_id}")
def delete_device(
    device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return devices.delete_device(device_id, db)
