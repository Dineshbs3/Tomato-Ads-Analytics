import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    order_id,
    COUNT(*) AS total_records
FROM orders_clean
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY total_records DESC;
""").fetchall()

print("Remaining Duplicate Order IDs:")

for row in result:
    print(row)

con.close()