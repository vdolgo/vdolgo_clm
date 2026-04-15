from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CounterpartyBase(BaseModel):
    name: str = Field(..., max_length=500)
    inn: str | None = Field(default=None, max_length=12)
    kpp: str | None = Field(default=None, max_length=9)
    address: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None


class CounterpartyCreate(CounterpartyBase):
    pass


class CounterpartyRead(CounterpartyBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
