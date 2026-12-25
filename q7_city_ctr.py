
import duckdb

# Step 1: Connect database
con = duckdb.connect("tomato_ads.duckdb")

# Step 2: Calculate City-wise Clicks and Impressions
result = con.execute("""
WITH CityClicks AS (
    SELECT
        r.city,
        COUNT(c.click_id) AS total_clicks
    FROM ad_clicks c
    JOIN campaigns cp
        ON c.campaign_id = cp.campaign_id
    JOIN restaurants r
        ON cp.restaurant_id = r.restaurant_id
    GROUP BY r.city
),

CityImpressions AS (
    SELECT
        r.city,
        SUM(i.impressions) AS total_impressions
    FROM ad_impressions i
    JOIN campaigns cp
        ON i.campaign_id = cp.campaign_id
    JOIN restaurants r
        ON cp.restaurant_id = r.restaurant_id
    GROUP BY r.city
)

SELECT
    cc.city,
    cc.total_clicks,
    ci.total_impressions,
    ROUND(
        cc.total_clicks * 100.0 / ci.total_impressions,
        2
    ) AS ctr_percentage
FROM CityClicks cc
JOIN CityImpressions ci
    ON cc.city = ci.city
ORDER BY ctr_percentage DESC;
""").fetchall()

# Step 3: Display results
print("City-wise CTR Results")

for row in result:
    print(row)

# Step 4: Show highest CTR city
if result:
    print("\nHighest CTR City:", result[0][0])
    print("Highest CTR:", result[0][3], "%")

# Step 5: Close database
con.close()
