import numpy as np
import pandas as pd


def _pretty_name(raw):
    """'cat__method_Card' -> 'method = Card', 'num__amount_pkr' -> 'amount_pkr'."""
    name = raw.split("__", 1)[-1]
    if name.startswith("method_"):
        return "method = " + name[len("method_"):]
    return name


def explain_one(pipe, amount, method):
    """Har feature ka contribution (log-odds mein) aur final probability return karta hai."""
    X = pd.DataFrame([{"amount_pkr": float(amount), "method": method}])
    prep = pipe.named_steps["prep"]
    clf = pipe.named_steps["clf"]

    x = prep.transform(X)[0]
    names = prep.get_feature_names_out()
    contrib = x * clf.coef_[0]

    logit = float(contrib.sum() + clf.intercept_[0])
    probability = float(1 / (1 + np.exp(-logit)))

    rows = [
        {"feature": _pretty_name(n), "contribution": float(c)}
        for n, c in zip(names, contrib)
        if abs(c) > 1e-9
    ]
    rows.sort(key=lambda r: abs(r["contribution"]), reverse=True)

    return {
        "contributions": rows,
        "intercept": float(clf.intercept_[0]),
        "logit": logit,
        "probability": probability,
    }