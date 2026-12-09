import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sales_database.db"
SQL_PATH = BASE_DIR / "SQL" / "01_create_tables.sql"

con = sqlite3.connect(DB_PATH)

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql = file.read()

con.executescript(sql)
con.commit()

print("Database setup completed!")

tables = con.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("\nCreated Tables:")
for table in tables:
    print("-", table[0])

con.close()
