def make_device(api, **fields):
    body = {"hostname": "edge", "host": "edge.invalid", "device_type": "cisco_ios"} | fields
    response = api.post("/devices/", json=body)
    assert response.status_code == 201, response.text
    return response.json()


def test_in_use_credential_and_proxy_cannot_be_deleted(api):
    credential = api.post("/credentials/", json={"name": "c", "username": "u"}).json()
    proxy = api.post("/proxies/", json={"name": "p", "host": "proxy.invalid"}).json()
    device = make_device(api, credential_id=credential["id"], proxy_id=proxy["id"])
    assert api.delete(f"/credentials/{credential['id']}").status_code == 409
    assert api.delete(f"/proxies/{proxy['id']}").status_code == 409
    assert api.delete(f"/devices/{device['id']}").status_code == 204
    assert api.delete(f"/credentials/{credential['id']}").status_code == 204
    assert api.delete(f"/proxies/{proxy['id']}").status_code == 204


def test_deleting_project_ungroups_devices(api):
    project = api.post("/projects/", json={"name": "Lab"}).json()
    device = make_device(api, project_id=project["id"])
    assert api.delete(f"/projects/{project['id']}").status_code == 204
    assert api.get(f"/devices/{device['id']}").json()["project_id"] is None


def test_unknown_references_return_404(api):
    response = api.post(
        "/devices/",
        json={"hostname": "e", "host": "e.invalid", "device_type": "cisco_ios", "proxy_id": 999},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Proxy not found"


def test_patch_null_clears_optional_and_rejects_required(api):
    project = api.post("/projects/", json={"name": "Lab"}).json()
    device = make_device(api, project_id=project["id"], description="rack 4")
    url = f"/devices/{device['id']}"
    cleared = api.patch(url, json={"project_id": None, "description": None}).json()
    assert (cleared["project_id"], cleared["description"]) == (None, None)
    assert api.patch(url, json={"hostname": None}).status_code == 422


def test_input_validation(api):
    base = {"hostname": "e", "host": "e.invalid", "device_type": "cisco_ios"}
    assert api.post("/devices/", json=base | {"port": 70000}).status_code == 422
    assert api.post("/devices/", json=base | {"device_type": "toaster"}).status_code == 422
    assert api.post("/devices/", json=base | {"hostname": "x" * 101}).status_code == 422


def test_list_pagination(api):
    for i in range(3):
        api.post("/projects/", json={"name": f"p{i}"})
    names = [p["name"] for p in api.get("/projects/", params={"limit": 2, "offset": 1}).json()]
    assert names == ["p1", "p2"]
    assert api.get("/projects/", params={"limit": 0}).status_code == 422
