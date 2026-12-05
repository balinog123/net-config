from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.proxy import Proxy
from app.routers.auth import get_current_user
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/proxies", tags=["proxies"])

class ProxyCreate(BaseModel):
    name: str
    host: str
    port: int = 1080
    type: str = "SOCKS5"
    username: Optional[str] = None
    password: Optional[str] = None
    description: Optional[str] = None

class ProxyUpdate(BaseModel):
    name: Optional[str] = None
    host: Optional[str] = None
    port: Optional[int] = None
    username: Optional[str] = None
    password: Optional[str] = None

@router.get("/")
def list_proxies(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    proxies = db.query(Proxy).all()
    # Never return passwords
    return [{"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username} for p in proxies]

@router.get("/{proxy_id}")
def get_proxy(proxy_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Proxy not found")
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}

@router.post("/")
def create_proxy(data: ProxyCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    p = Proxy(**data.model_dump())
    db.add(p)
    db.commit()
    db.refresh(p)
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}

@router.patch("/{proxy_id}")
def update_proxy(proxy_id: int, data: ProxyUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Proxy not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(p, key, value)
    db.commit()
    db.refresh(p)
    return {"id": p.id, "name": p.name, "host": p.host, "port": p.port, "username": p.username}

@router.delete("/{proxy_id}")
def delete_proxy(proxy_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    p = db.query(Proxy).filter(Proxy.id == proxy_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Proxy not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
