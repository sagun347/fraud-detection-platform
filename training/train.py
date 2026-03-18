import json

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split


DATA_PATH = "data/fraud_dataset.csv"
MODEL_PATH = "artifacts/models/fraud_model_v1.pkl"
METRICS_PATH = "artifacts/metrics/fraud_model_v1.json"


def train():
    df = pd.read_csv(DATA_PATH)

    df = df.drop(columns=["nameOrig", "nameDest", "isFlaggedFraud"], errors="ignore")

    y = df["isFraud"]
    X = df.drop(columns=["isFraud"])

    X = pd.get_dummies(X, columns=["type"], drop_first=False)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced",
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    metrics = {
        "precision": float(precision_score(y_test, preds, zero_division=0)),
        "recall": float(recall_score(y_test, preds, zero_division=0)),
        "f1": float(f1_score(y_test, preds, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_test, probs)),
        "feature_columns": list(X.columns),
    }

    artifact = {
        "model": model,
        "feature_columns": list(X.columns),
    }

    joblib.dump(artifact, MODEL_PATH)

    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=2)

    print("Model saved to:", MODEL_PATH)
    print("Metrics saved to:", METRICS_PATH)
    print("Metrics:", metrics)


if __name__ == "__main__":
    train()
