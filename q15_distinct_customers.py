
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    COUNT(DISTINCT c.customer_id) AS unique_customers
FROM ad_clicks c
JOIN orders_final_clean o
    ON c.customer_id = o.customer_id
    AND c.restaurant_id = o.restaurant_id
    AND o.order_ts > c.click_ts
    AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
WHERE o.status = 'delivered';
""").fetchone()

print("Distinct Customers with Ad Click and Order:", result[0])

con.close()

