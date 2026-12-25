import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
    SELECT
        status,
        COUNT(*) AS total_orders,
        SUM(items_value_inr) AS total_items_value
    FROM orders
    GROUP BY status
    ORDER BY total_orders DESC
""")

print("STATUS | TOTAL ORDERS | TOTAL VALUE")

for row in result.fetchall():
    print(row)

con.close()