from fastapi import APIRouter

from app.api.v1 import contracts, counterparties, health

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(counterparties.router)
api_router.include_router(contracts.router)
