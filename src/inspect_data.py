import pandas as pd

DATA_PATH = "data/payments.csv"
TARGET = "is_flagged_fraud"

df = pd.read_csv(DATA_PATH)

print("=== SHAPE (rows, columns) ===")
print(df.shape)

print("\n=== COLUMNS AND DATA TYPES ===")
print(df.dtypes)

print("\n=== FIRST 5 ROWS ===")
print(df.head())

print("\n=== MISSING VALUES PER COLUMN ===")
print(df.isnull().sum())

print(f"\n=== DUPLICATE ROWS: {df.duplicated().sum()} ===")

if TARGET in df.columns:
    print(f"\n=== TARGET '{TARGET}' COUNTS ===")
    print(df[TARGET].value_counts())
    print("\n=== TARGET PERCENTAGES ===")
    print((df[TARGET].value_counts(normalize=True) * 100).round(2))
else:
    print(f"\nWARNING: '{TARGET}' column nahi mila. Columns ko dobara check karein.")

print("\n=== NUMERIC SUMMARY ===")
print(df.describe())