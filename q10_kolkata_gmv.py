
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
WITH WeeklyGMV AS (
    SELECT
        DATE_TRUNC('week', order_ts) AS week,
        SUM(items_value_inr) AS weekly_gmv
    FROM orders_final_clean
    WHERE city = 'Kolkata'
      AND status = 'delivered'
    GROUP BY week
),
WeekComparison AS (
    SELECT
        week,
        weekly_gmv,
        LAG(weekly_gmv) OVER (ORDER BY week) AS previous_week_gmv
    FROM WeeklyGMV
)
SELECT
    week,
    previous_week_gmv,
    weekly_gmv,
    ROUND(previous_week_gmv - weekly_gmv, 2) AS gmv_fall
FROM WeekComparison
ORDER BY weekly_gmv ASC
LIMIT 1;
""").fetchone()

print("Lowest GMV Week:", result[0])
print("Previous Week GMV:", result[1])
print("Lowest Week GMV:", result[2])
print("GMV Fall:", result[3])

con.close()

