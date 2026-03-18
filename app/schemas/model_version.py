from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ModelVersionCreate(BaseModel):
    version_name: str
    artifact_path: str
    metrics_path: Optional[str] = None
    precision_score: Optional[float] = None
    recall_score: Optional[float] = None
    f1_score: Optional[float] = None
    roc_auc: Optional[float] = None
    is_active: bool = False


class ModelVersionResponse(BaseModel):
    id: int
    version_name: str
    artifact_path: str
    metrics_path: Optional[str] = None
    precision_score: Optional[float] = None
    recall_score: Optional[float] = None
    f1_score: Optional[float] = None
    roc_auc: Optional[float] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
