
import pandas as pd
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output files
input_file = BASE_DIR / "Dataset" / "Sample-Superstore.csv"
output_file = BASE_DIR / "Dataset" / "superstore_cleaned.csv"

# Read original dataset
df = pd.read_csv(input_file, sep="\t", encoding="latin1")

print("========== ORIGINAL DATA ==========")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("\nColumn Names:")
print(df.columns.tolist())

# 1. Clean column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# 2. Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 3. Remove duplicate records
duplicates = df.duplicated().sum()
print("\nDuplicate Records:", duplicates)

df = df.drop_duplicates()

# 4. Convert date columns
for col in ["order_date", "ship_date"]:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )

# 5. Convert numeric columns
numeric_columns = [
    "sales", "profit", "quantity", "discount"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

# 6. Handle missing values
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna("Unknown")

# Remove rows with missing essential values
required_columns = [
    col for col in ["order_id", "order_date", "sales"]
    if col in df.columns
]

df = df.dropna(subset=required_columns)

# 7. Save cleaned dataset
df.to_csv(output_file, index=False)

print("\n========== CLEANING COMPLETED ==========")
print("Remaining Rows:", df.shape[0])
print("Remaining Columns:", df.shape[1])
print("Remaining Missing Values:")
print(df.isnull().sum())

print("\nCleaned Dataset Saved Successfully!")
print(output_file)
