# Fraud Detection API Platform

A production-style machine learning backend platform for detecting fraudulent financial transactions using FastAPI, PostgreSQL, and a trained RandomForest model.

## Features

- FastAPI backend
- Transaction ingestion endpoints
- Fraud prediction endpoint
- Model registry with active model tracking
- PostgreSQL persistence
- ML training pipeline
- Saved model artifacts and metrics
- Prediction logging

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- scikit-learn
- pandas
- joblib

## Current Endpoints

### Transactions
- `POST /transactions`
- `GET /transactions`
- `GET /transactions/{transaction_id}`

### Models
- `POST /models/register`
- `GET /models`

### Predictions
- `POST /predict`

## ML Workflow

1. Train fraud model using the PaySim dataset
2. Save trained model artifact and metrics
3. Register model in the API
4. Mark model as active
5. Use `/predict` to score transactions in real time

## Example Prediction Response

```json
{
  "prediction_id": 2,
  "transaction_id": 35,
  "model_version": "fraud_model_v1",
  "fraud_probability": 0.3386,
  "predicted_label": 0,
  "risk_level": "low"
}
eof
