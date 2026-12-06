import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = "data/payments.csv"
TARGET = "is_flagged_fraud"
NUMERIC_FEATURES = ["amount_pkr"]
CATEGORICAL_FEATURES = ["method"]


def load_data(path=DATA_PATH):
    """CSV load karke features (X) aur target (y) return karta hai."""
    df = pd.read_csv(path)
    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df[TARGET]
    return X, y


def split_data(X, y, test_size=0.2, random_state=42):
    """Stratified split: fraud ka ratio train aur test dono mein same rehta hai."""
    return train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=random_state
    )


def build_preprocessor():
    """Amount ko scale karta hai, method ko one-hot encode karta hai."""
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )