from uuid import UUID, uuid4
from datetime import datetime
from typing import Any
from sqlmodel import SQLModel, Field, Column
from sqlalchemy import JSON


class CallEvent(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    call_id: UUID = Field(foreign_key="call.id", index=True)
    tenant_id: UUID = Field(foreign_key="tenant.id", index=True)
    event_type: str
    payload: dict[str, Any] = Field(default_factory=dict, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
