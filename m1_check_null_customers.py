import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    status,
    COUNT(*) AS total_orders
FROM orders_clean
WHERE customer_id IS NULL
GROUP BY status
ORDER BY total_orders DESC;
""").fetchall()

print("Orders with Missing Customer IDs:")

for row in result:
    print(row)

con.close()