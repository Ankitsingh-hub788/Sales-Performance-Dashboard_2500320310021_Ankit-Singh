import sqlite3
import csv
from pathlib import Path

db_path = Path("sales_database.db")
output = Path("PowerBI_Data")
output.mkdir(exist_ok=True)

tables = [
    "FACT_SALES",
    "DIM_CUSTOMER",
    "DIM_PRODUCT",
    "DIM_DATE",
    "DIM_GEOGRAPHY"
]

conn = sqlite3.connect(db_path)

for table in tables:
    cursor = conn.execute(f'SELECT * FROM "{table}"')
    columns = [item[0] for item in cursor.description]
    rows = cursor.fetchall()

    output_file = output / f"{table}.csv"

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"Exported {table}: {len(rows)} rows")

conn.close()
print("\nAll five tables exported successfully!")
