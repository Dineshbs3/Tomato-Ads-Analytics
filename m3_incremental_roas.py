
import duckdb
import pandas as pd

# Connect to database
con = duckdb.connect("tomato_ads.duckdb", read_only=True)

# Load matched pairs
matched = pd.read_csv("m3_matched_pairs.csv")

# Estimated incremental GMV
average_incremental_gmv = matched["did"].mean()
matched_count = len(matched)

total_incremental_gmv = average_incremental_gmv * matched_count

# Get campaign spend for matched treatment restaurants
con.register("matched_pairs", matched)

spend_query = """
WITH treatment_launch AS (
    SELECT
        m.treatment_id AS restaurant_id,
        MIN(c.start_date) AS launch_date
    FROM matched_pairs m
    JOIN campaigns c
        ON m.treatment_id = c.restaurant_id
    GROUP BY m.treatment_id
),
treatment_spend AS (
    SELECT
        t.restaurant_id,
        SUM(a.cost_inr) AS ad_spend
    FROM treatment_launch t
    LEFT JOIN ad_clicks a
        ON a.restaurant_id = t.restaurant_id
        AND a.click_ts >= CAST(t.launch_date AS TIMESTAMP)
        AND a.click_ts < CAST(t.launch_date + INTERVAL 28 DAY AS TIMESTAMP)
    GROUP BY t.restaurant_id
)
SELECT
    COUNT(*) AS treatment_restaurants,
    SUM(COALESCE(ad_spend, 0)) AS total_ad_spend
FROM treatment_spend
"""

spend_result = con.execute(spend_query).fetchone()

treatment_restaurants = spend_result[0]
total_ad_spend = spend_result[1]

# Incremental ROAS
incremental_roas = (
    total_incremental_gmv / total_ad_spend
    if total_ad_spend > 0
    else None
)

print("\nINCREMENTAL ROAS ANALYSIS")
print("-------------------------------")

print("Matched treatment restaurants:", matched_count)

print(
    "Average incremental GMV:",
    round(average_incremental_gmv, 2)
)

print(
    "Estimated total incremental GMV:",
    round(total_incremental_gmv, 2)
)

print("Treatment restaurants with launch dates:", treatment_restaurants)

print("Total ad spend:", round(total_ad_spend, 2))

if incremental_roas is not None:
    print("Incremental ROAS:", round(incremental_roas, 2), "x")
else:
    print("Incremental ROAS could not be calculated.")

print("\nNote: Preliminary observational estimate.")
print("Spend window: First 28 days from campaign launch.")

con.close()
