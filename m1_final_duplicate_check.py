import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT *
FROM orders_clean
WHERE order_id IN (
    'O0657796',
    'O0258968',
    'O0727467',
    'O0088332',
    'O0008197'
)
ORDER BY order_id;
""").fetchall()

print("Duplicate Order Details:")

for row in result:
    print(row)

con.close()