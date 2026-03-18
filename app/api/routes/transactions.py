from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models.transaction import Transaction
from app.db.session import get_db
from app.schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter()


@router.post("/transactions", response_model=TransactionResponse, status_code=201)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db)):
    existing_transaction = (
        db.query(Transaction)
        .filter(Transaction.external_transaction_id == payload.external_transaction_id)
        .first()
    )

    if existing_transaction:
        raise HTTPException(
            status_code=400,
            detail="Transaction with this external_transaction_id already exists."
        )

    transaction = Transaction(
        external_transaction_id=payload.external_transaction_id,
        transaction_type=payload.transaction_type,
        amount=payload.amount,
        oldbalance_org=payload.oldbalance_org,
        newbalance_orig=payload.newbalance_orig,
        oldbalance_dest=payload.oldbalance_dest,
        newbalance_dest=payload.newbalance_dest,
        sender_id=payload.sender_id,
        receiver_id=payload.receiver_id,
        timestamp=payload.timestamp,
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


@router.get("/transactions", response_model=List[TransactionResponse])
def list_transactions(db: Session = Depends(get_db)):
    transactions = db.query(Transaction).order_by(Transaction.id.desc()).all()
    return transactions


@router.get("/transactions/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = (
        db.query(Transaction)
        .filter(Transaction.id == transaction_id)
        .first()
    )

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found.")

    return transaction
