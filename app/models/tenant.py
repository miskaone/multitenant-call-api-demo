from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field


class Tenant(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    api_key: str = Field(unique=True, index=True)
    is_active: bool = True
