from uuid import UUID
from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict


class CallEventCreate(BaseModel):
    event_type: str
    payload: dict[str, Any] = {}


class CallEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    call_id: UUID
    tenant_id: UUID
    event_type: str
    payload: dict[str, Any]
    created_at: datetime
