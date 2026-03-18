from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models.model_version import ModelVersion
from app.db.models.prediction import Prediction
from app.db.models.transaction import Transaction
from app.db.session import get_db
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.prediction_service import run_prediction

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse, status_code=201)
def predict_transaction(payload: PredictionRequest, db: Session = Depends(get_db)):
    active_model = (
        db.query(ModelVersion)
        .filter(ModelVersion.is_active == True)
        .first()
    )

    if not active_model:
        raise HTTPException(status_code=400, detail="No active model found.")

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

    fraud_probability, predicted_label, risk_level, active_model = run_prediction(
        transaction,
        db,
    )

    prediction = Prediction(
        transaction_id=transaction.id,
        model_version_id=active_model.id,
        fraud_probability=fraud_probability,
        predicted_label=predicted_label,
        risk_level=risk_level,
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return PredictionResponse(
        prediction_id=prediction.id,
        transaction_id=transaction.id,
        model_version=active_model.version_name,
        fraud_probability=prediction.fraud_probability,
        predicted_label=prediction.predicted_label,
        risk_level=prediction.risk_level,
        created_at=prediction.created_at,
    )
