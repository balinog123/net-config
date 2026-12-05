from app.core.config import settings
from app.core.db import SessionLocal
from app.core.security import verify_password
from app.models.user import User
from app.seed import seed


def test_seed_preserves_existing_account(client, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_USERNAME", "bootstrap")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "test-only")
    seed()
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "changed")
    seed()
    with SessionLocal() as db:
        admin = db.query(User).filter_by(username="bootstrap").one()
        assert admin.role == "admin"
        assert verify_password("test-only", admin.hashed_password)
