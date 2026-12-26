import duckdb
con = duckdb.connect("tomato_ads.duckdb", read_only=True)
query = """
WITH latest_click AS (
    SELECT
        o.order_id,
        DATE_DIFF('hour', c.click_ts, o.order_ts) AS hours_after_click,
        ROW_NUMBER() OVER (
            PARTITION BY o.order_id
            ORDER BY c.click_ts DESC
        ) AS rn
    FROM fact_orders o
    JOIN fact_ad_clicks c
      ON o.customer_id = c.customer_id
     AND o.restaurant_id = c.restaurant_id
     AND c.click_ts <= o.order_ts
    WHERE o.status = 'delivered'
)
SELECT
    COUNT(CASE WHEN hours_after_click <= 24 THEN 1 END) AS day_1,
    COUNT(CASE WHEN hours_after_click <= 168 THEN 1 END) AS day_7,
    COUNT(CASE WHEN hours_after_click <= 336 THEN 1 END) AS day_14,
    COUNT(*) AS all_history
FROM latest_click
WHERE rn = 1;
"""
print(con.execute(query).fetchdf().to_string(index=False))
