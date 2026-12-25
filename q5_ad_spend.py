import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
    SELECT SUM(cost_inr)
    FROM ad_clicks
""").fetchone()

print("Total Ad Spend: ₹", result[0])

con.close()