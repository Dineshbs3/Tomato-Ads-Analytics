import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
    SELECT
        SUM(items_value_inr) AS total_gmv
    FROM orders
    WHERE status = 'delivered'
""").fetchone()

print("Total GMV:", result[0])

con.close()