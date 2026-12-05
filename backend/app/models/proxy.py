from sqlalchemy import Column, Integer, String

from app.core.db import Base


class Proxy(Base):
    __tablename__ = "proxies"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    host = Column(String(100), nullable=False)
    port = Column(Integer, default=1080)
    type = Column(String(20), default="SOCKS5")
    username = Column(String(100))
    password = Column(String(255))
    description = Column(String(255))
