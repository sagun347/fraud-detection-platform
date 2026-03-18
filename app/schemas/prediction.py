from datetime import datetime

from pydantic import BaseModel

from app.schemas.transaction import TransactionCreate


class PredictionRequest(TransactionCreate):
    pass


class PredictionResponse(BaseModel):
    prediction_id: int
    transaction_id: int
    model_version: str
    fraud_probability: float
    predicted_label: int
    risk_level: str
    created_at: datetime
