def test_login_rejections(client):
    missing = client.get("/auth/me")
    assert missing.status_code == 401
    invalid = client.get("/auth/me", headers={"Authorization": "Bearer invalid"})
    assert invalid.status_code == 401
    assert invalid.headers["WWW-Authenticate"] == "Bearer"
    assert (
        client.post("/auth/login", data={"username": "tester", "password": "wrong"}).status_code
        == 401
    )


def test_authenticated_user(api):
    assert api.get("/auth/me").json()["username"] == "tester"
    assert api.get("/users/").status_code == 403
