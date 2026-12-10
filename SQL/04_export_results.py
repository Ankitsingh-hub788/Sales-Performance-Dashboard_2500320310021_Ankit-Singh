import sqlite3
import csv
import re
from pathlib import Path

# Project paths
DB_PATH = Path("sales_database.db")
SQL_PATH = Path("SQL/03_analysis_queries.sql")
OUTPUT_DIR = Path("SQL/Results")

# Output filenames
filenames = {
    1: "01_overall_sales.csv",
    2: "02_category_sales.csv",
    3: "03_region_performance.csv",
    4: "04_top_10_products.csv",
    5: "05_top_10_customers.csv",
    6: "06_monthly_sales_trend.csv",
    7: "07_loss_making_products.csv",
    8: "08_segment_performance.csv"
}

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read SQL queries
sql_content = SQL_PATH.read_text(encoding="utf-8-sig")

pattern = r"-- QUERY:\s*(\d+)\.\s*(.*?)\n(.*?);"
queries = re.findall(pattern, sql_content, re.DOTALL)

if len(queries) != 8:
    raise ValueError(
        f"Expected 8 queries, but found {len(queries)}"
    )

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("\n========== SQL QUERY EXECUTION ==========\n")

for number, title, query in queries:

    query_number = int(number)

    cursor.execute(query.strip())

    columns = [item[0] for item in cursor.description]
    rows = cursor.fetchall()

    output_file = OUTPUT_DIR / filenames[query_number]

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"Query {query_number}: {title.strip()}")
    print(f"Rows exported: {len(rows)}")
    print(f"Saved: {output_file}")
    print("-" * 45)

conn.close()

print("\nSUCCESS: All 8 SQL query results exported!")
