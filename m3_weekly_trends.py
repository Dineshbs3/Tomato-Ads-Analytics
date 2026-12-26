
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

query = """
WITH first_campaign AS (
    SELECT
        restaurant_id,
        MIN(start_date) AS launch_date
    FROM campaigns
    GROUP BY restaurant_id
),

weeks AS (
    SELECT CAST(gs AS DATE) AS week_start
    FROM generate_series(
        DATE '2026-04-06',
        DATE '2026-09-28',
        INTERVAL 7 DAY
    ) AS t(gs)
),

restaurant_weeks AS (
    SELECT
        r.restaurant_id,
        r.city,
        r.cuisine,
        w.week_start,
        CASE
            WHEN fc.restaurant_id IS NOT NULL THEN 'Treatment'
            ELSE 'Control'
        END AS group_name,
        fc.launch_date
    FROM restaurants r
    CROSS JOIN weeks w
    LEFT JOIN first_campaign fc
        ON r.restaurant_id = fc.restaurant_id
),

weekly_orders AS (
    SELECT
        restaurant_id,
        CAST(DATE_TRUNC('week', order_ts) AS DATE) AS week_start,
        SUM(items_value_inr) AS weekly_gmv,
        COUNT(*) AS delivered_orders
    FROM orders_final_clean
    WHERE status = 'delivered'
    GROUP BY 1, 2
)

SELECT
    rw.week_start,
    rw.group_name,
    COUNT(*) AS restaurants,
    ROUND(AVG(COALESCE(wo.weekly_gmv, 0)), 2)
        AS avg_gmv_per_restaurant,
    SUM(COALESCE(wo.delivered_orders, 0))
        AS total_delivered_orders
FROM restaurant_weeks rw
LEFT JOIN weekly_orders wo
    ON rw.restaurant_id = wo.restaurant_id
    AND rw.week_start = wo.week_start
GROUP BY 1, 2
ORDER BY 1, 2;
"""

print("WEEKLY TREATMENT VS CONTROL TRENDS")
print("----------------------------------")

for row in con.execute(query).fetchall():
    print(row)

print("\nCAMPAIGN LAUNCH COHORTS")
print("-----------------------")

cohorts = con.execute("""
SELECT
    DATE_TRUNC('month', start_date) AS launch_month,
    COUNT(DISTINCT restaurant_id) AS restaurants
FROM (
    SELECT restaurant_id, MIN(start_date) AS start_date
    FROM campaigns
    GROUP BY restaurant_id
)
GROUP BY 1
ORDER BY 1
""").fetchall()

for row in cohorts:
    print(row)

con.close()

