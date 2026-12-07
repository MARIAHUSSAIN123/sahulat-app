import json
from pathlib import Path

METRICS_PATH = Path("models/metrics.json")
THRESHOLD_PATH = Path("models/threshold.json")


def _load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


FAQ = [
    (["model", "algorithm", "logistic", "random forest"],
     "The app uses a Logistic Regression model. It was chosen over Random Forest because it had the higher "
     "PR-AUC in 5-fold cross-validation (0.380 vs 0.206)."),
    (["threshold", "cutoff", "limit"],
     "The decision threshold is {threshold:.4f}. A payment is flagged when its model score is at or above this value. "
     "It was chosen on training data only, not on the test set."),
    (["accuracy"],
     "Accuracy is misleading here. Only 1.16% of payments are fraud, so a model that calls everything normal gets "
     "98.8% accuracy but catches no fraud. That is why we use precision, recall and PR-AUC."),
    (["recall"],
     "On the held-out test set, recall is {recall:.3f}: the model caught 1 of the 12 fraud cases. This is the main "
     "limitation of the project."),
    (["precision"],
     "On the held-out test set, precision is {precision:.3f}: the one payment that was flagged was a real fraud."),
    (["pr-auc", "pr auc", "auc"],
     "PR-AUC on the test set is {pr_auc:.3f}. It measures the precision-recall trade-off and suits rare classes "
     "like fraud. A random guess would score about 0.012."),
    (["limitation", "weakness", "problem with"],
     "Main limitations: low recall (1 of 12 frauds caught on the test set), a high threshold, a small test set, "
     "synthetic data, only two features (amount and method), and a single shared login password."),
    (["data", "dataset", "payments"],
     "The dataset is the synthetic Sahulat payments file: 5,088 rows, with 59 fraud cases (1.16%). There are no "
     "missing values or duplicates."),
    (["feature", "input", "column"],
     "The model uses two features: amount_pkr (numeric) and method (one of six payment methods). Identifiers like "
     "payment_id and booking_id are not used."),
    (["history", "database", "sqlite", "save"],
     "Every prediction is saved in an SQLite database (database/sahulat.db). The history survives an app restart."),
    (["log", "logs"],
     "The app writes events such as model load, prediction requests, saves and validation failures to logs/app.log. "
     "Logs contain no names, phone numbers, emails or card numbers."),
    (["login", "password", "secure", "security"],
     "The dashboard is protected by a shared password, stored in Streamlit secrets and never committed to GitHub. "
     "Individual user accounts are a next step."),
    (["next", "future", "improve"],
     "Next steps: time features from paid_at, probability calibration, a threshold based on business cost, and a "
     "larger real-world-like dataset."),
    (["project", "this app", "overview", "summary", "tell me about"],
     "Sahulat FraudGuard AI is a payment risk monitor built for the Sahulat FemHack 2026. It flags risky payments "
     "using a Logistic Regression model trained on synthetic data. You can check single payments, upload CSV "
     "batches, view history and logs, and ask me questions here."),
]

FALLBACK = (
    "Sorry, I don't have an answer for that. Try asking about the model, threshold, accuracy, recall, precision, "
    "PR-AUC, limitations, data, history, logs, login, project or next steps."
)


def answer(question):
    """Predefined question ka jawab deta hai, real metrics ke saath."""
    text = (question or "").lower()
    metrics = _load(METRICS_PATH)
    threshold = _load(THRESHOLD_PATH).get("threshold", 0.0)
    values = {
        "threshold": float(threshold),
        "pr_auc": float(metrics.get("test_pr_auc", 0.0)),
        "precision": float(metrics.get("test_precision", 0.0)),
        "recall": float(metrics.get("test_recall", 0.0)),
    }
    for keywords, template in FAQ:
        if any(k in text for k in keywords):
            return template.format(**values)
    return FALLBACK


def faq_entries():
    """All FAQ entries with the real metric values filled in, for the floating chat widget."""
    metrics = _load(METRICS_PATH)
    threshold = _load(THRESHOLD_PATH).get("threshold", 0.0)
    values = {
        "threshold": float(threshold),
        "pr_auc": float(metrics.get("test_pr_auc", 0.0)),
        "precision": float(metrics.get("test_precision", 0.0)),
        "recall": float(metrics.get("test_recall", 0.0)),
    }
    return [{"keys": keywords, "text": template.format(**values)} for keywords, template in FAQ]