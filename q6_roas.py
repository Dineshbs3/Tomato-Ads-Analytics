import duckdb

con = duckdb.connect("tomato_ads.duckdb")

# Step 1: Attributed Revenue
revenue = con.execute("""
WITH RankedOrders AS (
    SELECT
        c.click_id,
        o.order_id,
        o.items_value_inr,
        ROW_NUMBER() OVER (
            PARTITION BY o.order_id
            ORDER BY c.click_ts DESC
        ) AS rn
    FROM ad_clicks c
    JOIN orders_final_clean o
        ON c.customer_id = o.customer_id
        AND c.restaurant_id = o.restaurant_id
    WHERE o.order_ts > c.click_ts
      AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
      AND o.status = 'delivered'
)
SELECT SUM(items_value_inr)
FROM RankedOrders
WHERE rn = 1;
""").fetchone()[0]

# Step 2: Total Ad Spend
ad_spend = con.execute("""
    SELECT SUM(cost_inr)
    FROM ad_clicks
""").fetchone()[0]

# Step 3: Calculate ROAS
roas = revenue / ad_spend

print("Attributed Revenue:", revenue)
print("Total Ad Spend:", ad_spend)
print("Boost ROAS:", round(roas, 2), "x")

con.close()
