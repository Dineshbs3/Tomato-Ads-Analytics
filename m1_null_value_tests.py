import duckdb

con = duckdb.connect("tomato_ads.duckdb")

tables = {
    "orders_clean": ["order_id", "restaurant_id", "customer_id", "order_ts", "status"],
    "ad_clicks": ["click_id", "restaurant_id", "customer_id", "click_ts", "campaign_id"],
    "restaurants": ["restaurant_id", "name", "city", "cuisine"],
    "campaigns": ["campaign_id", "restaurant_id", "start_date", "end_date"]
}

for table, columns in tables.items():
    for column in columns:
        query = f"""
        SELECT COUNT(*)
        FROM {table}
        WHERE {column} IS NULL
        """

        count = con.execute(query).fetchone()[0]

        status = "PASS" if count == 0 else "FAIL"

        print(f"{table} - {column}: {status} | Missing: {count}")

con.close()