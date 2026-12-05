from app.core.security import decrypt
from app.database import SessionLocal
from app.models.credential import Credential


def test_secrets_are_encrypted_and_never_returned(api):
    secrets = dict(password="first", enable_password="second", private_key="third")
    result = api.post("/credentials/", json=dict(name="lab", username="operator", **secrets))
    assert result.status_code == 200
    credential = result.json()
    assert set(credential) == {"id", "name", "username"}
    url = f"/credentials/{credential['id']}"
    assert api.get(url).json() == credential
    assert api.patch(url, json={"password": "updated"}).json() == credential
    with SessionLocal() as db:
        stored = db.get(Credential, credential["id"])
        for field, value in (secrets | {"password": "updated"}).items():
            ciphertext = getattr(stored, field)
            assert ciphertext != value
            assert decrypt(ciphertext) == value
