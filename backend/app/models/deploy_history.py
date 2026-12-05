from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.core.db import Base


class DeployHistory(Base):
    __tablename__ = "deploy_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    config_sent: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Enum("success", "fail"))
    log: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime | None] = mapped_column(DateTime, server_default=func.now())
    # History outlives the rows it points to, so every reference is cleared on delete.
    device_id: Mapped[int | None] = mapped_column(ForeignKey("devices.id", ondelete="SET NULL"))
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    template_id: Mapped[int | None] = mapped_column(ForeignKey("templates.id", ondelete="SET NULL"))
    project_id: Mapped[int | None] = mapped_column(ForeignKey("projects.id", ondelete="SET NULL"))

    device = relationship("Device")
    user = relationship("User")
    template = relationship("Template")
    project = relationship("Project")
