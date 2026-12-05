from sqlalchemy import Column, Integer, String, Text

from app.core.db import Base


class Credential(Base):
    __tablename__ = "credentials"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    username = Column(String(100), nullable=False)
    password = Column(Text)
    enable_password = Column(Text)
    private_key = Column(Text)
