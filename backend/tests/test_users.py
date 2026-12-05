import pytest

from app.core.db import SessionLocal
from app.core.security import hash_password
from app.models.user import User


@pytest.fixture
def admin(client):
    with SessionLocal.begin() as db:
        db.add(
            User(
                username="root",
                email="root@example.org",
                role="admin",
                hashed_password=hash_password("admin-password"),
            )
        )
    token = client.post(
        "/auth/login", data={"username": "root", "password": "admin-password"}
    ).json()["access_token"]
    client.headers["Authorization"] = f"Bearer {token}"
    return client


def me(client):
    return client.get("/auth/me").json()


def test_invalid_role_and_duplicate_email(admin):
    body = {"username": "new", "email": "new@example.org", "password": "pw"}
    assert admin.post("/users/", json=body | {"role": "root"}).status_code == 422
    assert admin.post("/users/", json=body).status_code == 201
    other = body | {"username": "other"}
    assert admin.post("/users/", json=other).status_code == 409
    assert admin.post("/users/", json=other | {"password": "x" * 73}).status_code == 422


def test_last_admin_is_protected(admin):
    my_id = me(admin)["id"]
    assert admin.delete(f"/users/{my_id}").status_code == 409
    assert admin.patch(f"/users/{my_id}", json={"role": "user"}).status_code == 409
    assert admin.patch(f"/users/{my_id}", json={"role": None}).status_code == 422


def test_deleted_user_keeps_their_projects(admin):
    body = {"username": "temp", "email": "temp@example.org", "password": "pw", "role": "admin"}
    temp = admin.post("/users/", json=body).json()
    token = admin.post("/auth/login", data={"username": "temp", "password": "pw"}).json()[
        "access_token"
    ]
    project = admin.post(
        "/projects/", json={"name": "Owned"}, headers={"Authorization": f"Bearer {token}"}
    ).json()
    assert admin.delete(f"/users/{temp['id']}").status_code == 204
    assert admin.get(f"/projects/{project['id']}").json()["created_by"] is None
