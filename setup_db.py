import duckdb

# Create database
con = duckdb.connect("tomato_ads.duckdb")

# Load CSV files as views
files = [
    "orders",
    "ad_clicks",
    "ad_impressions",
    "restaurants",
    "campaigns",
    "calendar",
    "sessions"
]

for table in files:
    con.execute(f"""
        CREATE OR REPLACE VIEW {table} AS
        SELECT * FROM read_csv_auto('{table}.csv')
    """)

    count = con.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(table, "Rows:", count)

print("\nDatabase setup completed!")

con.close() 