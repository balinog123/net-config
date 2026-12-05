def test_project_lifecycle(api):
    project = api.post("/projects/", json={"name": "Lab"}).json()
    url = f"/projects/{project['id']}"
    assert api.get(url).json() == project
    assert api.patch(url, json={"name": "Office"}).json()["name"] == "Office"
    assert api.get("/projects/").json()[0]["id"] == project["id"]
    assert api.delete(url).json() == {"ok": True}
    assert api.get(url).status_code == 404
