import os
import secrets
from pathlib import Path

import pytest
from alembic.config import Config
from cryptography.fernet import Fernet
from fastapi.testclient import TestClient

from alembic import command

# Override all connection settings before importing the application.
os.environ.update(
    DB_HOST="127.0.0.1",
    DB_PORT=os.getenv("TEST_DB_PORT", "43306"),
    DB_NAME="netconfig_test",
    DB_USER="test",
    DB_PASSWORD="test",
    JWT_SECRET=secrets.token_urlsafe(32),
    FERNET_KEY=Fernet.generate_key().decode(),
)

from app.core.db import Base, SessionLocal
from app.core.security import hash_password
from app.main import app
from app.models.user import User


@pytest.fixture(scope="session", autouse=True)
def migrate():
    root = Path(__file__).resolve().parents[1]
    cfg = Config(root / "alembic.ini")
    cfg.set_main_option("script_location", str(root / "alembic"))
    command.upgrade(cfg, "head")


@pytest.fixture
def client():
    with SessionLocal.begin() as db:
        for table in reversed(Base.metadata.sorted_tables):
            db.execute(table.delete())
        db.add(
            User(
                username="tester",
                email="test@example.org",
                role="user",
                hashed_password=hash_password("test-password"),
            )
        )
    with TestClient(app) as client:
        yield client


@pytest.fixture
def api(client):
    response = client.post("/auth/login", data={"username": "tester", "password": "test-password"})
    assert response.status_code == 200
    client.headers["Authorization"] = "Bearer " + response.json()["access_token"]
    return client
