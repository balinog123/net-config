from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import Page, get_current_user, paginate
from app.schemas.devices import DeviceCreate, DeviceUpdate, Read
from app.services import devices

router = APIRouter(prefix="/devices", tags=["devices"])


@router.get("/", response_model=list[Read])
def list_devices(
    page: Page = Depends(paginate),
    project_id: int | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return devices.list_devices(project_id, db, page.limit, page.offset)


@router.get("/{device_id}", response_model=Read)
def get_device(
    device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return devices.get_device(device_id, db)


@router.post("/", response_model=Read, status_code=status.HTTP_201_CREATED)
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


@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(
    device_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    devices.delete_device(device_id, db)
