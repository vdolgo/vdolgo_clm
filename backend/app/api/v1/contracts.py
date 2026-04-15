from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.contract import Contract, ContractStatus
from app.schemas.contract import ContractCreate, ContractRead, ContractUpdate

router = APIRouter(prefix="/contracts", tags=["contracts"])


@router.get("", response_model=list[ContractRead])
async def list_contracts(
    db: AsyncSession = Depends(get_db),
    status_filter: ContractStatus | None = Query(default=None, alias="status"),
    counterparty_id: int | None = None,
    limit: int = 50,
    offset: int = 0,
) -> list[Contract]:
    stmt = select(Contract).order_by(Contract.id.desc())
    if status_filter:
        stmt = stmt.where(Contract.status == status_filter)
    if counterparty_id:
        stmt = stmt.where(Contract.counterparty_id == counterparty_id)
    stmt = stmt.limit(limit).offset(offset)
    res = await db.execute(stmt)
    return list(res.scalars().unique().all())


@router.post("", response_model=ContractRead, status_code=status.HTTP_201_CREATED)
async def create_contract(
    payload: ContractCreate, db: AsyncSession = Depends(get_db)
) -> Contract:
    entity = Contract(**payload.model_dump())
    db.add(entity)
    await db.commit()
    await db.refresh(entity)
    return entity


@router.get("/{contract_id}", response_model=ContractRead)
async def get_contract(contract_id: int, db: AsyncSession = Depends(get_db)) -> Contract:
    entity = await db.get(Contract, contract_id)
    if entity is None:
        raise HTTPException(status_code=404, detail="Contract not found")
    return entity


@router.patch("/{contract_id}", response_model=ContractRead)
async def update_contract(
    contract_id: int, payload: ContractUpdate, db: AsyncSession = Depends(get_db)
) -> Contract:
    entity = await db.get(Contract, contract_id)
    if entity is None:
        raise HTTPException(status_code=404, detail="Contract not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(entity, k, v)
    await db.commit()
    await db.refresh(entity)
    return entity


@router.delete("/{contract_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contract(contract_id: int, db: AsyncSession = Depends(get_db)) -> None:
    entity = await db.get(Contract, contract_id)
    if entity is None:
        raise HTTPException(status_code=404, detail="Contract not found")
    await db.delete(entity)
    await db.commit()
