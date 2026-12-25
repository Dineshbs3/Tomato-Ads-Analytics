
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""

WITH LaunchDates AS (
    SELECT
        restaurant_id,
        MIN(start_date) AS launch_date
    FROM campaigns
    GROUP BY restaurant_id
),

AOV_Results AS (
    SELECT
        SUM(
            CASE
                WHEN o.order_ts >= l.launch_date - INTERVAL 30 DAY
                 AND o.order_ts < l.launch_date
                THEN o.items_value_inr
            END
        ) AS before_revenue,

        COUNT(
            CASE
                WHEN o.order_ts >= l.launch_date - INTERVAL 30 DAY
                 AND o.order_ts < l.launch_date
                THEN o.order_id
            END
        ) AS before_orders,

        SUM(
            CASE
                WHEN o.order_ts >= l.launch_date
                 AND o.order_ts < l.launch_date + INTERVAL 30 DAY
                THEN o.items_value_inr
            END
        ) AS after_revenue,

        COUNT(
            CASE
                WHEN o.order_ts >= l.launch_date
                 AND o.order_ts < l.launch_date + INTERVAL 30 DAY
                THEN o.order_id
            END
        ) AS after_orders

    FROM LaunchDates l
    JOIN orders_final_clean o
        ON l.restaurant_id = o.restaurant_id

    WHERE o.status = 'delivered'
)

SELECT
    ROUND(before_revenue / NULLIF(before_orders, 0), 2)
        AS before_aov,

    ROUND(after_revenue / NULLIF(after_orders, 0), 2)
        AS after_aov,

    ROUND(
        after_revenue / NULLIF(after_orders, 0)
        - before_revenue / NULLIF(before_orders, 0),
        2
    ) AS aov_difference

FROM AOV_Results;

""").fetchone()

print("Before Boost AOV:", result[0])
print("After Boost AOV:", result[1])
print("AOV Difference:", result[2])

con.close()

