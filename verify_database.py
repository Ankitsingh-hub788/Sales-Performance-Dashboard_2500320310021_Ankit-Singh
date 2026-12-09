import sqlite3

con = sqlite3.connect("sales_database.db")
con.execute("PRAGMA foreign_keys = ON")

print("FOREIGN KEY ERRORS:")
errors = con.execute("PRAGMA foreign_key_check").fetchall()
print(errors if errors else "No errors found!")

print("\nFACT SALES RECORDS:")
print(con.execute("SELECT COUNT(*) FROM FACT_SALES").fetchone()[0])

con.close()
