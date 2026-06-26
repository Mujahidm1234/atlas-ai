from pydantic import BaseModel
from datetime import datetime


class WorkflowCreate(BaseModel):
    name: str
    description: str | None = None


class WorkflowResponse(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }