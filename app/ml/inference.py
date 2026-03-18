import joblib
import pandas as pd
from sqlalchemy.orm import Session

from app.db.models.model_version import ModelVersion


_model_cache = None
_feature_columns = None
_loaded_version = None


def load_active_model(db: Session):
    global _model_cache
    global _feature_columns
    global _loaded_version

    active_model = (
        db.query(ModelVersion)
        .filter(ModelVersion.is_active == True)
        .first()
    )

    if not active_model:
        raise Exception("No active model found")

    if _model_cache is None or _loaded_version != active_model.version_name:
        artifact = joblib.load(active_model.artifact_path)

        _model_cache = artifact["model"]
        _feature_columns = artifact["feature_columns"]
        _loaded_version = active_model.version_name

    return _model_cache, _feature_columns, active_model


def build_feature_vector(transaction, feature_columns):
    data = {
        "step": transaction.timestamp.hour if transaction.timestamp else 0,
        "amount": transaction.amount,
        "oldbalanceOrg": transaction.oldbalance_org,
        "newbalanceOrig": transaction.newbalance_orig,
        "oldbalanceDest": transaction.oldbalance_dest,
        "newbalanceDest": transaction.newbalance_dest,
    }

    df = pd.DataFrame([data])

    df = pd.get_dummies(df)

    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_columns]

    return df


def predict(model, feature_vector):
    prob = model.predict_proba(feature_vector)[0][1]
    return float(prob)
