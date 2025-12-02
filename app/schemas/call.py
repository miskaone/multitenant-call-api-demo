from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CallCreate(BaseModel):
    from_number: str
    to_number: str


class CallUpdate(BaseModel):
    status: str | None = None


class CallResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    tenant_id: UUID
    from_number: str
    to_number: str
    status: str
    created_at: datetime
    updated_at: datetime
