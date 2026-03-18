from fastapi import APIRouter

from app.api.routes import health, models, predict, transactions

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(transactions.router, tags=["Transactions"])
api_router.include_router(models.router, tags=["Models"])
api_router.include_router(predict.router, tags=["Predictions"])
