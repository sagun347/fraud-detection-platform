from app.ml.inference import build_feature_vector, load_active_model, predict


def run_prediction(transaction, db):
    model, feature_columns, active_model = load_active_model(db)

    features = build_feature_vector(transaction, feature_columns)

    fraud_probability = predict(model, features)

    if fraud_probability >= 0.8:
        risk = "high"
    elif fraud_probability >= 0.4:
        risk = "medium"
    else:
        risk = "low"

    label = 1 if fraud_probability >= 0.5 else 0

    return fraud_probability, label, risk, active_model
