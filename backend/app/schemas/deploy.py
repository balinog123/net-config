from pydantic import BaseModel


class DeployRequest(BaseModel):
    device_id: int
    config: str
    template_id: int = None
