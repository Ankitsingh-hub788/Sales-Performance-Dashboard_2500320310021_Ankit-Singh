import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sales_database.db"
SQL_PATH = BASE_DIR / "SQL" / "03_analysis_queries.sql"

con = sqlite3.connect(DB_PATH)

sql_text = SQL_PATH.read_text(encoding="utf-8")
sections = sql_text.split("-- QUERY:")

for section in sections:
    if not section.strip():
        continue

    lines = section.strip().splitlines()
    title = lines[0].strip()
    query = "\n".join(lines[1:]).strip()

    if not query:
        continue

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    cursor = con.execute(query)
    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    print(" | ".join(columns))
    print("-" * 65)

    for row in rows:
        print(" | ".join(str(value) for value in row))

    print("Total rows:", len(rows))

con.close()
print("\nSQL ANALYSIS COMPLETED!")
