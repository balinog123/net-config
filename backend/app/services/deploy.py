import json

from netmiko import ConnectHandler
from sqlalchemy.orm import Session

from app.core.db import get_or_404
from app.core.errors import Conflict, ServiceError
from app.core.security import decrypt
from app.models.credential import Credential
from app.models.deploy_history import DeployHistory
from app.models.device import Device
from app.models.template import Template
from app.schemas.deploy import DeployRequest

# Device replies that mean a configuration line was rejected (Cisco IOS style).
ERROR_PATTERN = r"%\s*(Invalid input|Incomplete command|Ambiguous command|Unknown command)"


def _event(kind: str, message: str, **extra) -> str:
    return json.dumps({"type": kind, "message": message, **extra}) + "\n"


def deploy(data: DeployRequest, db: Session, current_user):
    # Everything that can be checked before connecting fails as a normal HTTP error.
    device = get_or_404(db, Device, data.device_id, "Device")
    if device.credential_id is None:
        raise Conflict("Device has no credential assigned")
    credential = get_or_404(db, Credential, device.credential_id, "Credential")
    if data.template_id is not None:
        get_or_404(db, Template, data.template_id, "Template")
    lines = [line for line in data.config.splitlines() if line.strip()]
    if not lines:
        raise ServiceError("Configuration contains no commands")

    connection_params = {
        "device_type": device.device_type,
        "host": device.host,
        "port": device.port,
        "username": credential.username,
        "password": decrypt(credential.password) if credential.password else None,
        "secret": decrypt(credential.enable_password) if credential.enable_password else None,
    }
    history_fields = {
        "device_id": device.id,
        "project_id": device.project_id,
        "user_id": current_user.id,
        "template_id": data.template_id,
        "config_sent": data.config,
    }

    def record(status: str, log: str) -> bool:
        try:
            db.add(DeployHistory(**history_fields, status=status, log=log))
            db.commit()
            return True
        except Exception:
            db.rollback()
            return False

    def stream():
        transcript = []
        try:
            yield _event("status", "Connecting...")
            with ConnectHandler(**connection_params) as conn:
                if credential.enable_password:
                    conn.enable()
                yield _event("status", "Connected.")
                conn.config_mode()
                for i, line in enumerate(lines, start=1):
                    output = conn.send_config_set(
                        [line],
                        enter_config_mode=False,
                        exit_config_mode=False,
                        error_pattern=ERROR_PATTERN,
                    )
                    transcript.append(f"{line}\n{output}")
                    yield _event("command", line, output=output)
                    yield _event("progress", f"{i}/{len(lines)}")
                conn.exit_config_mode()
        except Exception as e:
            db.rollback()
            record("fail", "\n".join([*transcript, str(e)]))
            yield _event("error", str(e))
            return

        if record("success", "\n".join(transcript)):
            yield _event("success", "Deploy completed.")
        else:
            yield _event("error", "Configuration was applied, but the history entry was not saved.")

    return stream()
