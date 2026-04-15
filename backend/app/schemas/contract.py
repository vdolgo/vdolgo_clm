from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.contract import ContractStatus


class CounterpartyBrief(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    inn: str | None = None


class ContractBase(BaseModel):
    number: str = Field(..., max_length=100)
    title: str = Field(..., max_length=500)
    subject: str | None = None
    counterparty_id: int
    responsible_user_id: int | None = None
    status: ContractStatus = ContractStatus.draft
    date_start: date | None = None
    date_end: date | None = None
    amount: Decimal | None = None
    currency: str = Field(default="RUB", min_length=3, max_length=3)


class ContractCreate(ContractBase):
    pass


class ContractUpdate(BaseModel):
    number: str | None = None
    title: str | None = None
    subject: str | None = None
    counterparty_id: int | None = None
    responsible_user_id: int | None = None
    status: ContractStatus | None = None
    date_start: date | None = None
    date_end: date | None = None
    amount: Decimal | None = None
    currency: str | None = None


class ContractRead(ContractBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
    counterparty: CounterpartyBrief | None = None
