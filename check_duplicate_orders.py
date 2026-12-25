import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT *
FROM orders
WHERE order_id IN (
    SELECT order_id
    FROM orders
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
ORDER BY order_id
LIMIT 10;
""").fetchall()

for row in result:
    print(row)

con.close()