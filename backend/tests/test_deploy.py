import json
from unittest.mock import patch

import pytest
from netmiko.exceptions import ConfigInvalidException


@pytest.fixture
def device(api):
    project = api.post("/projects/", json={"name": "Lab"}).json()
    credential = api.post("/credentials/", json={"name": "Lab", "username": "operator"}).json()
    return api.post(
        "/devices/",
        json={
            "hostname": "lab",
            "host": "router.invalid",
            "device_type": "cisco_ios",
            "credential_id": credential["id"],
            "project_id": project["id"],
        },
    ).json()


def run(api, payload, configure=None):
    with patch("app.services.deploy.ConnectHandler") as connect:
        conn = connect.return_value.__enter__.return_value
        conn.send_config_set.return_value = "output"
        if configure:
            configure(connect, conn)
        response = api.post("/deploy/", json=payload)
    events = [json.loads(line) for line in response.text.splitlines()]
    return response, events


def test_deploy_success_streams_output_and_records_project(api, device):
    response, events = run(api, {"device_id": device["id"], "config": "hostname lab\n\n"})
    assert response.headers["content-type"].startswith("application/x-ndjson")
    assert [e["type"] for e in events] == ["status", "status", "command", "progress", "success"]
    assert events[2]["output"] == "output"
    row = api.get("/history/").json()[0]
    assert row["status"] == "success"
    assert row["log"] == "hostname lab\noutput"
    assert row["project_id"] == device["project_id"]
    assert row["created_at"].endswith(("Z", "+00:00"))


def test_connection_failure_is_recorded(api, device):
    def offline(connect, conn):
        connect.side_effect = OSError("offline")

    _, events = run(api, {"device_id": device["id"], "config": "hostname lab"}, offline)
    assert [e["type"] for e in events] == ["status", "error"]
    row = api.get("/history/").json()[0]
    assert (row["status"], row["log"]) == ("fail", "offline")


def test_rejected_line_stops_deploy_and_fails(api, device):
    def reject_second(connect, conn):
        conn.send_config_set.side_effect = ["ok", ConfigInvalidException("% Invalid input")]

    _, events = run(api, {"device_id": device["id"], "config": "a\nb\nc"}, reject_second)
    assert [e["type"] for e in events] == [
        "status",
        "status",
        "command",
        "progress",
        "error",
    ]
    row = api.get("/history/").json()[0]
    assert row["status"] == "fail"
    assert row["log"] == "a\nok\n% Invalid input"


def test_unknown_template_is_rejected_before_connecting(api, device):
    response, _ = run(api, {"device_id": device["id"], "config": "x", "template_id": 999})
    assert response.status_code == 404
    assert api.get("/history/").json() == []


def test_device_without_credential_is_a_conflict(api):
    device = api.post(
        "/devices/", json={"hostname": "x", "host": "x.invalid", "device_type": "cisco_ios"}
    ).json()
    response, _ = run(api, {"device_id": device["id"], "config": "x"})
    assert response.status_code == 409
