
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    r.restaurant_id,
    r.name,
    r.city,
    SUM(a.cost_inr) AS total_ad_spend
FROM ad_clicks a
JOIN restaurants r
    ON a.restaurant_id = r.restaurant_id
GROUP BY
    r.restaurant_id,
    r.name,
    r.city
ORDER BY total_ad_spend DESC
LIMIT 1;
""").fetchone()

print("TOP AD SPENDING RESTAURANT")
print("--------------------------")
print("Restaurant ID:", result[0])
print("Restaurant Name:", result[1])
print("City:", result[2])
print("Total Ad Spend: ₹", round(result[3], 2))

con.close()
