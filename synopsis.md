# Synopsis

**Project:** Sahulat FraudGuard AI: Payment Risk Monitor

**Problem:** Payment fraud can cause financial loss and reduce user trust. Reviewing every
transaction by hand is slow and does not scale.

**Audience:** Sahulat operations and admin team.

**Approach:** Train and compare two supervised classification models (Logistic Regression and
Random Forest) on the synthetic Sahulat payments dataset (5,088 rows, 1.16% flagged). Logistic
Regression had the higher cross-validated PR-AUC and was selected. The decision threshold was
chosen on training data only. The model is served through a Streamlit dashboard that supports
single payments and CSV batches, stores prediction history in SQLite, and writes application
logs.

**Success criteria and results:**
- Held-out evaluation reported with precision, recall, F1 and PR-AUC: done (see README, `models/metrics.json`).
  Test PR-AUC 0.222, precision 1.000, recall 0.083, F1 0.154.
- Valid inputs receive predictions: done (tests 1 and 2).
- Invalid inputs are handled safely: done (test 3 for negative amount; test 4 for missing column).
- Records persist after restart: done (test 5).
- Logs and tests are demonstrated: done (`logs/app.log`, `tests.md`).

**Honest limitations:**
- Recall on the held-out test set is low (1 of 12 fraud cases found). The chosen threshold (0.997)
  is high, so the model flags only very confident cases. Results are expected to vary with a
  different threshold or a larger dataset.
- The test set has only 12 fraud cases, so the metrics are noisy.
- The data is synthetic, so the patterns may not match real fraud.
- Only two features (amount and payment method) are used.
- The model output is a decision-support score, not a proof of fraud.

**Next steps:** Add time-based features from `paid_at`, try a threshold chosen with a business
cost trade-off, calibrate the probabilities, and test on a larger, real-world-like dataset.