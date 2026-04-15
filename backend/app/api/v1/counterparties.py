from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.counterparty import Counterparty
from app.schemas.counterparty import CounterpartyCreate, CounterpartyRead

router = APIRouter(prefix="/counterparties", tags=["counterparties"])


@router.get("", response_model=list[CounterpartyRead])
async def list_counterparties(
    db: AsyncSession = Depends(get_db),
    limit: int = 50,
    offset: int = 0,
) -> list[Counterparty]:
    stmt = select(Counterparty).order_by(Counterparty.id.desc()).limit(limit).offset(offset)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.post("", response_model=CounterpartyRead, status_code=status.HTTP_201_CREATED)
async def create_counterparty(
    payload: CounterpartyCreate, db: AsyncSession = Depends(get_db)
) -> Counterparty:
    entity = Counterparty(**payload.model_dump())
    db.add(entity)
    await db.commit()
    await db.refresh(entity)
    return entity


@router.get("/{counterparty_id}", response_model=CounterpartyRead)
async def get_counterparty(
    counterparty_id: int, db: AsyncSession = Depends(get_db)
) -> Counterparty:
    entity = await db.get(Counterparty, counterparty_id)
    if entity is None:
        raise HTTPException(status_code=404, detail="Counterparty not found")
    return entity
