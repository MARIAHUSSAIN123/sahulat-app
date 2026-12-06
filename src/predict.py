import json
from pathlib import Path

import joblib
import pandas as pd

from src.logger import get_logger

MODEL_PATH = Path("models/fraud_pipeline.pkl")
THRESHOLD_PATH = Path("models/threshold.json")
MODEL_VERSION = "logistic_regression-v1"
ALLOWED_METHODS = [
    "Easypaisa", "Card", "JazzCash", "Cash on Service", "Raast", "Sahulat Wallet",
]
log = get_logger("predict")


def load_model():
    """Saved pipeline aur threshold load karta hai."""
    model = joblib.load(MODEL_PATH)
    threshold = json.loads(THRESHOLD_PATH.read_text())["threshold"]
    log.info("Model loaded from %s (threshold=%.4f)", MODEL_PATH, threshold)
    return model, threshold


def validate_input(amount, method):
    """Galat input ke liye error messages ki list return karta hai. Khali list = theek."""
    errors = []
    if amount is None or amount <= 0:
        errors.append("Amount 0 se zyada hona chahiye.")
    if method not in ALLOWED_METHODS:
        errors.append("Payment method valid nahi hai.")
    return errors


def predict_one(model, threshold, amount, method):
    """Ek transaction ka label (0/1) aur model score return karta hai."""
    X = pd.DataFrame([{"amount_pkr": float(amount), "method": method}])
    score = float(model.predict_proba(X)[0, 1])
    label = int(score >= threshold)
    return label, score


def predict_batch(model, threshold, df):
    """DataFrame (amount_pkr, method) ke har row par prediction add karta hai."""
    X = df[["amount_pkr", "method"]]
    scores = model.predict_proba(X)[:, 1]
    out = df.copy()
    out["model_score"] = scores
    out["predicted_label"] = (scores >= threshold).astype(int)
    return out