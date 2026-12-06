import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline

from src.preprocessing import load_data, split_data, build_preprocessor

MODEL_PATH = Path("models/fraud_pipeline.pkl")
SCORING = {
    "pr_auc": "average_precision",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
}


def build_models():
    """Dono candidate pipelines: preprocessing + classifier."""
    return {
        "logistic_regression": Pipeline([
            ("prep", build_preprocessor()),
            ("clf", LogisticRegression(class_weight="balanced", max_iter=1000)),
        ]),
        "random_forest": Pipeline([
            ("prep", build_preprocessor()),
            ("clf", RandomForestClassifier(
                n_estimators=200,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1,
            )),
        ]),
    }


def compare_models(X_train, y_train):
    """Sirf training data par cross-validation. Test set yahan use nahi hota."""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    results = {}
    for name, pipe in build_models().items():
        scores = cross_validate(pipe, X_train, y_train, cv=cv, scoring=SCORING)
        results[name] = {
            metric: scores[f"test_{metric}"].mean() for metric in SCORING
        }
        print(f"\n{name}")
        for metric, value in results[name].items():
            print(f"  {metric:<10}: {value:.4f}")
    return results


def train_and_save(X_train, y_train, best_name):
    """Best model ko poore training data par fit karke save karta hai."""
    best_pipe = build_models()[best_name]
    best_pipe.fit(X_train, y_train)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipe, MODEL_PATH)
    print(f"\nSaved '{best_name}' to {MODEL_PATH}")
    return best_pipe


if __name__ == "__main__":
    X, y = load_data()
    X_train, X_test, y_train, y_test = split_data(X, y)

    results = compare_models(X_train, y_train)
    best_name = max(results, key=lambda n: results[n]["pr_auc"])
    print(f"\nBest model by PR-AUC: {best_name}")

    train_and_save(X_train, y_train, best_name)