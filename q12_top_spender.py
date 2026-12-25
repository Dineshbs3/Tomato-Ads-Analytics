
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    restaurant_id,
    SUM(cost_inr) AS total_ad_spend
FROM ad_clicks
GROUP BY restaurant_id
ORDER BY total_ad_spend DESC
LIMIT 1;
""").fetchone()

print("Restaurant ID:", result[0])
print("Total Ad Spend:", result[1])

con.close()
result = con.execute("""
SELECT
    restaurant_id,
    name,
    city
FROM restaurants
WHERE restaurant_id = 'RCHE093';
""").fetchone()

print("Restaurant ID:", result[0])
print("Restaurant Name:", result[1])
print("City:", result[2])
