from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.proxies import ProxyCreate, ProxyUpdate, Read
from app.services import proxies

router = APIRouter(prefix="/proxies", tags=["proxies"])


@router.get("/", response_model=list[Read])
def list_proxies(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return proxies.list_proxies(db)


@router.get("/{proxy_id}", response_model=Read)
def get_proxy(proxy_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return proxies.get_proxy(proxy_id, db)


@router.post("/", response_model=Read)
def create_proxy(
    data: ProxyCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return proxies.create_proxy(data, db)


@router.patch("/{proxy_id}", response_model=Read)
def update_proxy(
    proxy_id: int,
    data: ProxyUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return proxies.update_proxy(proxy_id, data, db)


@router.delete("/{proxy_id}")
def delete_proxy(
    proxy_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return proxies.delete_proxy(proxy_id, db)
