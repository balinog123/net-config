from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.device import Device
from app.models.credential import Credential
from app.models.deploy_history import DeployHistory
from app.routers.auth import get_current_user
from app.core.security import decrypt
from pydantic import BaseModel
from netmiko import ConnectHandler
import json

router = APIRouter(prefix="/deploy", tags=["deploy"])

class DeployRequest(BaseModel):
    device_id: int
    config: str
    template_id: int = None

@router.post("/")
def deploy(data: DeployRequest, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    device = db.query(Device).filter(Device.id == data.device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    credential = db.query(Credential).filter(Credential.id == device.credential_id).first()
    if not credential:
        raise HTTPException(status_code=404, detail="Credential not found")

    def stream():
        try:
            connection_params = {
                "device_type": device.device_type,
                "host": device.host,
                "port": device.port,
                "username": credential.username,
                "password": decrypt(credential.password) if credential.password else None,
                "secret": decrypt(credential.enable_password) if credential.enable_password else None,
            }

            yield json.dumps({"type": "status", "message": "Connecting..."}) + "\n"

            with ConnectHandler(**connection_params) as conn:
                if credential.enable_password:
                    conn.enable()

                yield json.dumps({"type": "status", "message": "Connected."}) + "\n"

                lines = [l for l in data.config.split("\n") if l.strip()]
                total = len(lines)
                full_log = []

                for i, line in enumerate(lines):
                    output = conn.send_command_timing(line)
                    full_log.append(f"{line}\n{output}")
                    yield json.dumps({"type": "command", "message": line}) + "\n"
                    yield json.dumps({"type": "progress", "message": f"{i+1}/{total}"}) + "\n"

                log_text = "\n".join(full_log)
                history = DeployHistory(
                    device_id=device.id,
                    user_id=current_user.id,
                    template_id=data.template_id,
                    config_sent=data.config,
                    status="success",
                    log=log_text
                )
                db.add(history)
                db.commit()

                yield json.dumps({"type": "success", "message": "Deploy completed."}) + "\n"

        except Exception as e:
            history = DeployHistory(
                device_id=data.device_id,
                user_id=current_user.id,
                template_id=data.template_id,
                config_sent=data.config,
                status="fail",
                log=str(e)
            )
            db.add(history)
            db.commit()
            yield json.dumps({"type": "error", "message": str(e)}) + "\n"

    return StreamingResponse(stream(), media_type="text/event-stream")