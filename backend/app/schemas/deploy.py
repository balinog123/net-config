from pydantic import BaseModel, Field


class DeployRequest(BaseModel):
    device_id: int
    config: str = Field(min_length=1)
    template_id: int | None = None
