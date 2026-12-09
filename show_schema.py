import sqlite3

con = sqlite3.connect("sales_database.db")

tables = [
    "DIM_CUSTOMER",
    "DIM_PRODUCT",
    "DIM_DATE",
    "DIM_GEOGRAPHY",
    "FACT_SALES"
]

for table in tables:
    print("\n==========", table, "==========")

    columns = con.execute(
        f"PRAGMA table_info({table})"
    ).fetchall()

    for col in columns:
        print(
            "Column:", col[1],
            "| Type:", col[2],
            "| Primary Key:", col[5]
        )

    foreign_keys = con.execute(
        f"PRAGMA foreign_key_list({table})"
    ).fetchall()

    for fk in foreign_keys:
        print(
            "Foreign Key:", fk[3],
            "->", fk[2] + "." + fk[4]
        )

con.close()
