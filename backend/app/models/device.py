from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.db import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True)
    hostname = Column(String(100), nullable=False)
    host = Column(String(50), nullable=False)
    port = Column(Integer, default=22)
    device_type = Column(String(50), nullable=False)
    description = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())
    credential_id = Column(Integer, ForeignKey("credentials.id"), nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)
    proxy_id = Column(Integer, ForeignKey("proxies.id"), nullable=True)

    credential = relationship("Credential")
    project = relationship("Project")
    proxy = relationship("Proxy")
