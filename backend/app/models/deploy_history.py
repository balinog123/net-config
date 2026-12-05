from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.db import Base


class DeployHistory(Base):
    __tablename__ = "deploy_history"

    id = Column(Integer, primary_key=True)
    config_sent = Column(Text)
    status = Column(Enum("success", "fail"), nullable=False)
    log = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    device_id = Column(Integer, ForeignKey("devices.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    template_id = Column(Integer, ForeignKey("templates.id"))
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)

    device = relationship("Device")
    user = relationship("User")
    template = relationship("Template")
    project = relationship("Project")
