from datetime import datetime

from pydantic import BaseModel


class TransactionCreate(BaseModel):
    external_transaction_id: str
    transaction_type: str
    amount: float
    oldbalance_org: float
    newbalance_orig: float
    oldbalance_dest: float
    newbalance_dest: float
    sender_id: str
    receiver_id: str
    timestamp: datetime


class TransactionResponse(BaseModel):
    id: int
    external_transaction_id: str
    transaction_type: str
    amount: float
    oldbalance_org: float
    newbalance_orig: float
    oldbalance_dest: float
    newbalance_dest: float
    sender_id: str
    receiver_id: str
    timestamp: datetime
    created_at: datetime

    class Config:
        from_attributes = True
