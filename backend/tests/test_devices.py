def test_project_filter_and_partial_device_update(api):
    project = api.post("/projects/", json={"name": "Branch"}).json()
    device = {"hostname": "edge", "host": "edge.invalid", "device_type": "cisco_ios"}
    api.post("/devices/", json=device).raise_for_status()
    assigned = api.post("/devices/", json=device | {"project_id": project["id"]}).json()
    result = api.get("/devices/", params={"project_id": project["id"]})
    assert result.json() == [assigned]
    changed = api.patch(f"/devices/{assigned['id']}", json={"hostname": "branch-edge"})
    assert changed.json() == assigned | {"hostname": "branch-edge"}
