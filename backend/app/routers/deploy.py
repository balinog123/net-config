from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.dependencies import get_current_user
from app.schemas.deploy import DeployRequest
from app.services import deploy as deploy_service

router = APIRouter(prefix="/deploy", tags=["deploy"])


@router.post("/")
def deploy(
    data: DeployRequest, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return StreamingResponse(
        deploy_service.deploy(data, db, current_user), media_type="application/x-ndjson"
    )
