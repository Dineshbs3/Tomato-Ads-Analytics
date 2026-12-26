
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

query = """
WITH treated AS (
    SELECT DISTINCT restaurant_id FROM campaigns
),

weeks AS (
    SELECT CAST(gs AS DATE) AS week_start,
           ROW_NUMBER() OVER (ORDER BY gs) AS week_no
    FROM generate_series(
        DATE '2026-04-06',
        DATE '2026-05-25',
        INTERVAL 7 DAY
    ) AS t(gs)
),

groups AS (
    SELECT
        r.restaurant_id,
        CASE WHEN t.restaurant_id IS NOT NULL
             THEN 'Treatment' ELSE 'Control' END AS group_name
    FROM restaurants r
    LEFT JOIN treated t
        ON r.restaurant_id = t.restaurant_id
),

weekly AS (
    SELECT
        w.week_no,
        w.week_start,
        g.group_name,
        AVG(COALESCE(o.weekly_gmv, 0)) AS avg_gmv
    FROM groups g
    CROSS JOIN weeks w
    LEFT JOIN (
        SELECT
            restaurant_id,
            CAST(DATE_TRUNC('week', order_ts) AS DATE) AS week_start,
            SUM(items_value_inr) AS weekly_gmv
        FROM orders_final_clean
        WHERE status = 'delivered'
        GROUP BY 1, 2
    ) o
        ON g.restaurant_id = o.restaurant_id
        AND w.week_start = o.week_start
    GROUP BY 1, 2, 3
)

SELECT
    group_name,
    ROUND(REGR_SLOPE(avg_gmv, week_no), 2) AS weekly_gmv_slope,
    ROUND(REGR_R2(avg_gmv, week_no), 4) AS trend_r_squared
FROM weekly
GROUP BY group_name
ORDER BY group_name;
"""

print("PRE-CAMPAIGN PARALLEL TRENDS CHECK")
print("----------------------------------")

for row in con.execute(query).fetchall():
    print(row)

con.close()

