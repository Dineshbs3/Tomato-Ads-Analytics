
import duckdb

# Step 1: Connect to database
con = duckdb.connect("tomato_ads.duckdb")

# Step 2: Execute SQL query
result = con.execute("""

WITH ClickOrders AS (

    SELECT
        r.cuisine,
        c.click_id,

        MAX(
            CASE
                WHEN o.status = 'delivered' THEN 1
                ELSE 0
            END
        ) AS converted

    FROM ad_clicks c

    JOIN restaurants r
        ON c.restaurant_id = r.restaurant_id

    LEFT JOIN orders_final_clean o
        ON c.customer_id = o.customer_id
        AND c.restaurant_id = o.restaurant_id
        AND o.order_ts > c.click_ts
        AND o.order_ts <= c.click_ts + INTERVAL 7 DAY

    GROUP BY
        r.cuisine,
        c.click_id
)

SELECT
    cuisine,

    COUNT(*) AS total_clicks,

    SUM(converted) AS clicks_with_orders,

    ROUND(
        SUM(converted) * 100.0 / COUNT(*),
        2
    ) AS conversion_rate

FROM ClickOrders

GROUP BY cuisine

ORDER BY conversion_rate DESC;

""").fetchall()


# Step 3: Print results
print("Cuisine-wise Conversion Results")
print("--------------------------------")

for row in result:
    print(row)


# Step 4: Find highest conversion cuisine
if result:
    print("\nBest Conversion Cuisine:", result[0][0])
    print("Conversion Rate:", result[0][3], "%")


# Step 5: Close database
con.close()

