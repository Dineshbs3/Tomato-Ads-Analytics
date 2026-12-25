
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    DATE_TRUNC('week', order_ts) AS week,
    SUM(items_value_inr) AS weekly_gmv
FROM orders_final_clean
WHERE status = 'delivered'
GROUP BY week
ORDER BY week;
""").fetchall()

for row in result:
    print(row)

con.close()

