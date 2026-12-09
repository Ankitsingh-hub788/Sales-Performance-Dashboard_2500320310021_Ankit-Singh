import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "Dataset" / "superstore_cleaned.csv"
DB_PATH = BASE_DIR / "sales_database.db"

# Read cleaned dataset
df = pd.read_csv(CSV_PATH)

print("========== DATA IMPORT STARTED ==========")
print("CSV Records:", len(df))

# Convert dates
for col in ["order_date", "ship_date"]:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Convert postal codes safely
def clean_postal(value):
    if pd.isna(value):
        return ""
    return str(value).replace(".0", "")

df["postal_code"] = df["postal_code"].apply(clean_postal)

# Connect to database
con = sqlite3.connect(DB_PATH)
con.execute("PRAGMA foreign_keys = ON")

try:
    with con:
        # Clear previous imported data (safe to rerun)
        con.execute("DELETE FROM FACT_SALES")
        con.execute("DELETE FROM DIM_CUSTOMER")
        con.execute("DELETE FROM DIM_PRODUCT")
        con.execute("DELETE FROM DIM_DATE")
        con.execute("DELETE FROM DIM_GEOGRAPHY")

        # 1. Customer Dimension
        customers = df[
            ["customer_id", "customer_name", "segment"]
        ].drop_duplicates(subset=["customer_id"])

        con.executemany(
            """
            INSERT INTO DIM_CUSTOMER
            (customer_id, customer_name, segment)
            VALUES (?, ?, ?)
            """,
            customers.itertuples(index=False, name=None)
        )

        # 2. Product Dimension
        products = df[
            ["product_id", "category", "sub_category", "product_name"]
        ].drop_duplicates(subset=["product_id"])

        con.executemany(
            """
            INSERT INTO DIM_PRODUCT
            (product_id, category, sub_category, product_name)
            VALUES (?, ?, ?, ?)
            """,
            products.itertuples(index=False, name=None)
        )

        # 3. Date Dimension (order and ship dates)
        all_dates = pd.concat([
            df["order_date"],
            df["ship_date"]
        ]).dropna().drop_duplicates()

        date_records = []

        for date in all_dates:
            date_records.append((
                date.strftime("%Y-%m-%d"),
                date.year,
                (date.month - 1) // 3 + 1,
                date.month,
                date.strftime("%B"),
                date.day
            ))

        con.executemany(
            """
            INSERT INTO DIM_DATE
            (date_key, year, quarter, month, month_name, day)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            date_records
        )

        # 4. Geography Dimension
        geography = df[
            ["country", "city", "state", "postal_code", "region"]
        ].drop_duplicates()

        con.executemany(
            """
            INSERT INTO DIM_GEOGRAPHY
            (country, city, state, postal_code, region)
            VALUES (?, ?, ?, ?, ?)
            """,
            geography.itertuples(index=False, name=None)
        )

        # Create geography lookup
        geography_map = {}

        rows = con.execute(
            """
            SELECT geography_id, country, city, state,
                   postal_code, region
            FROM DIM_GEOGRAPHY
            """
        ).fetchall()

        for row in rows:
            key = tuple(row[1:])
            geography_map[key] = row[0]

        # 5. Sales Fact Table
        sales_records = []

        for row in df.itertuples(index=False):
            geo_key = (
                row.country,
                row.city,
                row.state,
                row.postal_code,
                row.region
            )

            sales_records.append((
                int(row.row_id),
                row.order_id,
                row.order_date.strftime("%Y-%m-%d"),
                row.ship_date.strftime("%Y-%m-%d"),
                row.ship_mode,
                row.customer_id,
                row.product_id,
                geography_map[geo_key],
                float(row.sales),
                int(row.quantity),
                float(row.discount),
                float(row.profit)
            ))

        con.executemany(
            """
            INSERT INTO FACT_SALES
            (
                row_id, order_id, order_date, ship_date,
                ship_mode, customer_id, product_id,
                geography_id, sales, quantity, discount, profit
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            sales_records
        )

    print("\n========== IMPORT COMPLETED ==========")

    for table in [
        "DIM_CUSTOMER",
        "DIM_PRODUCT",
        "DIM_DATE",
        "DIM_GEOGRAPHY",
        "FACT_SALES"
    ]:
        count = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"{table}: {count} records")

    print("\nTotal Sales:",
          con.execute("SELECT ROUND(SUM(sales), 2) FROM FACT_SALES").fetchone()[0])

    print("Total Profit:",
          con.execute("SELECT ROUND(SUM(profit), 2) FROM FACT_SALES").fetchone()[0])

except Exception:
    con.rollback()
    raise

finally:
    con.close()

print("\nDatabase import successful!")
