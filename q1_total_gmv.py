import duckdb
con = duckdb.connect("tomato_ads.duckdb")
result = con.execute("""
    SELECT
        SUM(items_value_inr) AS total_gmv
    FROM orders_final_clean
    WHERE status = 'delivered'
""").fetchone()
print("Q1 - Total Delivered GMV:", result[0])
con.close()
