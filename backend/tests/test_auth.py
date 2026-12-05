def test_login_rejections(client):
    assert client.get("/auth/me").status_code == 401
    assert client.get("/auth/me", headers={"Authorization": "Bearer invalid"}).status_code == 401
    assert (
        client.post("/auth/login", data={"username": "tester", "password": "wrong"}).status_code
        == 401
    )


def test_authenticated_user(api):
    assert api.get("/auth/me").json()["username"] == "tester"
    assert api.get("/users/").status_code == 403
