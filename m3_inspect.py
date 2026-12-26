
import duckdb

con = duckdb.connect("tomato_ads.duckdb", read_only=True)

print("\n========== AVAILABLE TABLES ==========")
tables = con.execute("SHOW TABLES").fetchall()

available = [t[0] for t in tables]

for table in available:
    print(table)

check_tables = [
    "city_date_context",
    "campaigns",
    "orders_final_clean",
    "restaurants",
    "dim_city",
    "dim_date"
]

for table in check_tables:

    if table in available:

        print(f"\n========== {table} ==========")

        print("\nCOLUMNS:")
        columns = con.execute(
            f"DESCRIBE SELECT * FROM {table}"
        ).fetchall()

        for col in columns:
            print(col[0], "-", col[1])

        print("\nSAMPLE DATA:")
        rows = con.execute(
            f"SELECT * FROM {table} LIMIT 5"
        ).fetchall()

        for row in rows:
            print(row)

con.close()
