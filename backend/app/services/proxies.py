from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.models.device import Device
from app.models.proxy import Proxy
from app.schemas.proxies import ProxyCreate, ProxyUpdate
from app.services.common import apply_changes, ensure_unused


def list_proxies(db: Session, limit: int, offset: int):
    return db.query(Proxy).order_by(Proxy.id).limit(limit).offset(offset).all()


def get_proxy(proxy_id: int, db: Session):
    return get_or_404(db, Proxy, proxy_id, "Proxy")


def create_proxy(data: ProxyCreate, db: Session):
    p = Proxy(**data.model_dump())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p


def update_proxy(proxy_id: int, data: ProxyUpdate, db: Session):
    p = get_proxy(proxy_id, db)
    apply_changes(p, data.changes())
    db.commit()
    db.refresh(p)
    return p


def delete_proxy(proxy_id: int, db: Session):
    p = get_proxy(proxy_id, db)
    ensure_unused(db, Device.proxy_id, p.id, "Proxy is assigned to devices")
    db.delete(p)
    db.commit()
