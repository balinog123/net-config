import json
from unittest.mock import patch

import pytest


@pytest.mark.parametrize("fails", [False, True])
def test_deploy_stream_and_history(api, fails):
    credential = api.post("/credentials/", json={"name": "Lab", "username": "operator"}).json()
    device = api.post(
        "/devices/",
        json={
            "hostname": "lab",
            "host": "router.invalid",
            "device_type": "cisco_ios",
            "credential_id": credential["id"],
        },
    ).json()
    with patch("app.services.deploy.ConnectHandler") as connect:
        if fails:
            connect.side_effect = OSError("offline")
        else:
            connect.return_value.__enter__.return_value.send_command_timing.return_value = "output"
        result = api.post("/deploy/", json={"device_id": device["id"], "config": "show version"})
    events = [json.loads(line)["type"] for line in result.text.splitlines()]
    assert events == (
        ["status", "error"] if fails else ["status", "status", "command", "progress", "success"]
    )
    row = api.get("/history/").json()[0]
    assert row["status"] == ("fail" if fails else "success")
    assert row["log"] == ("offline" if fails else "show version\noutput")
