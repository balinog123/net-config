from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.db import Base


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(primary_key=True)
    hostname: Mapped[str] = mapped_column(String(100))
    host: Mapped[str] = mapped_column(String(50))
    port: Mapped[int | None] = mapped_column(default=22)
    device_type: Mapped[str] = mapped_column(String(50))
    description: Mapped[str | None] = mapped_column(String(255))
    created_at: Mapped[datetime | None] = mapped_column(DateTime, server_default=func.now())
    # Credentials and proxies in use cannot be deleted; deleting a project ungroups its devices.
    credential_id: Mapped[int | None] = mapped_column(ForeignKey("credentials.id"))
    project_id: Mapped[int | None] = mapped_column(ForeignKey("projects.id", ondelete="SET NULL"))
    proxy_id: Mapped[int | None] = mapped_column(ForeignKey("proxies.id"))

    credential = relationship("Credential")
    project = relationship("Project")
    proxy = relationship("Proxy")
