from sqlalchemy.orm import Session

from app.core.errors import NotFound
from app.models.proxy import Proxy
from app.schemas.proxies import ProxyCreate, ProxyUpdate


def list_proxies(db: Session):
    proxies = db.query(Proxy).all()
    # Never return passwords
    return [
        {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}
        for p in proxies
    ]


def get_proxy(proxy_id: int, db: Session):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise NotFound("Proxy not found")
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}


def create_proxy(data: ProxyCreate, db: Session):
    p = Proxy(**data.model_dump())
    db.add(p)
    db.commit()
    db.refresh(p)
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}


def update_proxy(proxy_id: int, data: ProxyUpdate, db: Session):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise NotFound("Proxy not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(p, key, value)
    db.commit()
    db.refresh(p)
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}


def delete_proxy(proxy_id: int, db: Session):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise NotFound("Proxy not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
