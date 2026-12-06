# Sahulat FraudGuard AI: Payment Risk Monitor

An admin-facing Streamlit dashboard that scores payment transactions for fraud risk using a
supervised classification model, stores prediction history in SQLite, and logs application events.

Built for the Sahulat FemHack 2026 (Saylani IT), Option 2: Payment Fraud / Anomaly Detection.

> This is a decision-support tool. It does not give a guaranteed fraud verdict. The model score
> is a probability estimate, not a guaranteed risk value.

## Architecture

![Architecture](architecture.png)

Flow: Streamlit UI → validation and preprocessing → trained model → threshold → result. Predictions
are stored in SQLite and every event is written to the log file. Training runs offline
(`src/train.py`, `src/evaluate.py`); at runtime only the saved model is loaded.

## Dataset

- Source: Sahulat Data Pack (synthetic data generated for the hackathon). File used:
  `data/payments.csv`, copied from `clean/payments.csv` in the data pack.
- 5,088 rows, 6 columns. No missing values, no duplicate rows.
- Target: `is_flagged_fraud` (0 = not flagged, 1 = flagged). 59 flagged rows (1.16%).
- Features used: `amount_pkr` (numeric) and `method` (categorical, 6 values).
- Excluded: `payment_id` and `booking_id` (identifiers), and `paid_at` (not used in the baseline).

## Project structure

```
Sahulat-FraudGuard/
├── app.py                  # Streamlit UI (single payment, CSV upload, history & logs)
├── architecture.png        # Architecture diagram
├── data/payments.csv       # Synthetic payments dataset
├── database/sahulat.db     # SQLite prediction history (created on first run)
├── logs/app.log            # Application log (created on first run)
├── models/
│   ├── fraud_pipeline.pkl  # Saved preprocessing + model pipeline
│   ├── threshold.json      # Decision threshold chosen on training data only
│   └── metrics.json        # Final held-out test metrics
├── src/
│   ├── preprocessing.py    # Data loading, stratified split, preprocessing
│   ├── train.py            # Model comparison with 5-fold cross-validation, saves best model
│   ├── evaluate.py         # Threshold selection and final test evaluation
│   ├── predict.py          # Model loading, input validation, prediction
│   ├── database.py         # SQLite storage
│   └── logger.py           # Logging setup
├── tests/                  # Sample CSV files used for manual tests
├── tests.md                # Test cases with observed results
├── synopsis.md             # One-page project synopsis
├── README.md
└── requirements.txt
```

## Setup

Tested on Windows with Python 3.14. Python 3.10 or newer should work.

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

Copy `payments.csv` from the Sahulat Data Pack (`clean/` folder) into `data/` before training.

## Run

Run these from the project root, in this order:

```bash
python -m src.train       # compare models, save the best one
python -m src.evaluate    # choose the threshold, run the final test evaluation
streamlit run app.py      # start the dashboard
```

The trained model is saved in `models/`, so you can skip the first two steps and go straight to
`streamlit run app.py`. Run the first two only if you want to retrain.

## Method

1. **Split:** 80/20 stratified split (random_state=42). Train: 4,070 rows. Test: 1,018 rows.
   Fraud rate is kept about the same in both sets (~1.16%).
2. **Preprocessing:** `amount_pkr` is standardised and `method` is one-hot encoded. Both steps are
   inside the pipeline, so they are fitted on training data only.
3. **Models compared** (class_weight='balanced' for both), using 5-fold stratified cross-validation
   on training data only:

| Model | PR-AUC | Precision | Recall | F1 |
|---|---|---|---|---|
| Logistic Regression | **0.380** | 0.071 | 0.727 | 0.129 |
| Random Forest (200 trees) | 0.206 | 0.194 | 0.273 | 0.224 |

   Logistic Regression had the highest PR-AUC and was selected.

4. **Threshold:** chosen on out-of-fold training predictions by maximising F1 (threshold = 0.9973).
   The test set was not used for this choice.
5. **Final test evaluation** (run once):

| Metric | Value |
|---|---|
| PR-AUC | 0.222 |
| Precision | 1.000 |
| Recall | 0.083 |
| F1 | 0.154 |

Confusion matrix (rows = actual, columns = predicted):

|  | Predicted 0 | Predicted 1 |
|---|---|---|
| Actual 0 | 1006 | 0 |
| Actual 1 | 11 | 1 |

## Limitations

- **Low recall on the test set.** The model caught 1 of 12 fraud cases in the test set. The
  threshold is high (0.997), so the model flags only transactions it is very confident about.
- **Small test set.** There are only 12 fraud cases in the test set, so these metrics have a
  wide confidence interval. Cross-validation (PR-AUC 0.38) and test results (PR-AUC 0.22) differ
  a lot for this reason.
- **Synthetic data.** Patterns in this dataset may not match real payment fraud.
- **Few features.** Only `amount_pkr` and `method` are used. `paid_at` could add time-based
  signal, but it was not part of this version.
- **Score is not calibrated.** The probability is shown as a model estimate only.

## Logging and storage

- Each prediction is saved to `database/sahulat.db` with a reference, method, amount, label,
  score, threshold and model version. No names, emails, phone numbers or card details are stored.
- `logs/app.log` records app start, model load, prediction requests and results, database
  saves, and validation failures. Logs contain no personal data.
- History survives app restarts (verified).

## Tests

Five documented test cases with observed results are in `tests.md`. Sample CSV files for the
manual CSV tests are in `tests/`. All five tests pass.

## AI tools declaration

Claude (Anthropic) was used as an AI assistant for guidance, code drafting and debugging.
All code was run, checked and understood by the author before submission.

## Author

Maria