import json
from pathlib import Path

import numpy as np
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict

from src.preprocessing import load_data, split_data
from src.train import build_models

MODEL_NAME = "logistic_regression"
THRESHOLD_PATH = Path("models/threshold.json")
METRICS_PATH = Path("models/metrics.json")


def select_threshold(y_true, probs):
    """Precision-recall curve par wo threshold chuno jo F1 maximize kare."""
    precision, recall, thresholds = precision_recall_curve(y_true, probs)
    # precision_recall_curve ek extra point deta hai, use hata do
    precision, recall = precision[:-1], recall[:-1]
    f1 = 2 * precision * recall / np.clip(precision + recall, 1e-12, None)
    best = int(np.argmax(f1))
    stats = {
        "precision": float(precision[best]),
        "recall": float(recall[best]),
        "f1": float(f1[best]),
    }
    return float(thresholds[best]), stats


if __name__ == "__main__":
    X, y = load_data()
    X_train, X_test, y_train, y_test = split_data(X, y)

    # Step 1: Threshold sirf training data par (out-of-fold probabilities)
    pipe = build_models()[MODEL_NAME]
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    oof_probs = cross_val_predict(
        pipe, X_train, y_train, cv=cv, method="predict_proba"
    )[:, 1]

    threshold, val_stats = select_threshold(y_train, oof_probs)
    print(f"Chosen threshold (from training OOF): {threshold:.4f}")
    print(f"  OOF precision: {val_stats['precision']:.4f}")
    print(f"  OOF recall   : {val_stats['recall']:.4f}")
    print(f"  OOF F1       : {val_stats['f1']:.4f}")

    THRESHOLD_PATH.parent.mkdir(parents=True, exist_ok=True)
    THRESHOLD_PATH.write_text(json.dumps(
        {"model": MODEL_NAME, "threshold": threshold, "selection": "max F1 on training OOF"},
        indent=2,
    ))

    # Step 2: Poore training data par fit karo
    pipe.fit(X_train, y_train)

    # Step 3: Test set par FINAL evaluation (sirf ek baar)
    test_probs = pipe.predict_proba(X_test)[:, 1]
    test_preds = (test_probs >= threshold).astype(int)

    metrics = {
        "model": MODEL_NAME,
        "threshold": threshold,
        "test_pr_auc": float(average_precision_score(y_test, test_probs)),
        "test_precision": float(precision_score(y_test, test_preds, zero_division=0)),
        "test_recall": float(recall_score(y_test, test_preds, zero_division=0)),
        "test_f1": float(f1_score(y_test, test_preds, zero_division=0)),
        "confusion_matrix": confusion_matrix(y_test, test_preds).tolist(),
    }

    METRICS_PATH.write_text(json.dumps(metrics, indent=2))

    print("\n=== FINAL TEST RESULTS ===")
    for key, value in metrics.items():
        if key != "confusion_matrix":
            print(f"  {key:<16}: {value}")
    print(f"  confusion matrix : {metrics['confusion_matrix']}")
    print(f"\nSaved: {THRESHOLD_PATH}, {METRICS_PATH}")