import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
    SELECT COUNT(DISTINCT restaurant_id)
    FROM campaigns
""").fetchone()

print("Restaurants ran Boost:", result[0])

con.close()