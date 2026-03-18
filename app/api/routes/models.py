from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models.model_version import ModelVersion
from app.db.session import get_db
from app.schemas.model_version import ModelVersionCreate, ModelVersionResponse

router = APIRouter()


@router.post("/models/register", response_model=ModelVersionResponse, status_code=201)
def register_model(payload: ModelVersionCreate, db: Session = Depends(get_db)):
    existing_model = (
        db.query(ModelVersion)
        .filter(ModelVersion.version_name == payload.version_name)
        .first()
    )

    if existing_model:
        raise HTTPException(status_code=400, detail="Model version already exists.")

    if payload.is_active:
        db.query(ModelVersion).update({ModelVersion.is_active: False})

    model_version = ModelVersion(
        version_name=payload.version_name,
        artifact_path=payload.artifact_path,
        metrics_path=payload.metrics_path,
        precision_score=payload.precision_score,
        recall_score=payload.recall_score,
        f1_score=payload.f1_score,
        roc_auc=payload.roc_auc,
        is_active=payload.is_active,
    )

    db.add(model_version)
    db.commit()
    db.refresh(model_version)

    return model_version


@router.get("/models", response_model=List[ModelVersionResponse])
def list_models(db: Session = Depends(get_db)):
    models = db.query(ModelVersion).order_by(ModelVersion.id.desc()).all()
    return models
