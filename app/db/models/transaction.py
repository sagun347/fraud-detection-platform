from sqlalchemy import Column, DateTime, Float, Integer, String
from sqlalchemy.sql import func

from app.db.session import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    external_transaction_id = Column(String, unique=True, nullable=False, index=True)
    transaction_type = Column(String, nullable=False)
    amount = Column(Float, nullable=False)

    oldbalance_org = Column(Float, nullable=False)
    newbalance_orig = Column(Float, nullable=False)
    oldbalance_dest = Column(Float, nullable=False)
    newbalance_dest = Column(Float, nullable=False)

    sender_id = Column(String, nullable=False)
    receiver_id = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
