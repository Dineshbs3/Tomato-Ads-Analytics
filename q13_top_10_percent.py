
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
WITH RestaurantSpend AS (
    SELECT
        restaurant_id,
        SUM(cost_inr) AS total_spend
    FROM ad_clicks
    GROUP BY restaurant_id
),
RankedSpend AS (
    SELECT
        restaurant_id,
        total_spend,
        ROW_NUMBER() OVER (ORDER BY total_spend DESC) AS spend_rank
    FROM RestaurantSpend
),
SpendSummary AS (
    SELECT
        COUNT(*) AS advertiser_count,
        SUM(total_spend) AS total_ad_spend
    FROM RestaurantSpend
),
TopSpend AS (
    SELECT SUM(total_spend) AS top_spend
    FROM RankedSpend
    WHERE spend_rank <= CEIL(
        (SELECT advertiser_count * 0.10 FROM SpendSummary)
    )
)
SELECT
    advertiser_count,
    CEIL(advertiser_count * 0.10) AS top_10_count,
    top_spend,
    total_ad_spend,
    ROUND(top_spend * 100.0 / total_ad_spend, 2) AS spend_share
FROM SpendSummary, TopSpend;
""").fetchone()

print("Total Advertisers:", result[0])
print("Top 10% Advertisers:", result[1])
print("Top 10% Spend:", result[2])
print("Total Ad Spend:", result[3])
print("Top 10% Spend Share:", result[4], "%")

con.close()
