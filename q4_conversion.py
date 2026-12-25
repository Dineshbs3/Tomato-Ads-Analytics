import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
    SELECT COUNT(DISTINCT c.click_id)
    FROM ad_clicks c
    JOIN orders_final_clean o
        ON c.customer_id = o.customer_id
        AND c.restaurant_id = o.restaurant_id
    WHERE o.order_ts > c.click_ts
      AND o.status = 'delivered'
""").fetchone()

print("Unique Clicks with Orders:", result[0])
conversion_rate = (66254 / 804876) * 100
print("Click-to-Order Conversion:", round(conversion_rate, 2), "%")

con.close()
