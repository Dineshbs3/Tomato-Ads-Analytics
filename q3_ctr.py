import duckdb

con = duckdb.connect("tomato_ads.duckdb")

clicks = con.execute("""
    SELECT COUNT(*)
    FROM ad_clicks
""").fetchone()[0]

impressions = con.execute("""
    SELECT SUM(impressions)
    FROM ad_impressions
""").fetchone()[0]

ctr = (clicks / impressions) * 100

print("Total Clicks:", clicks)
print("Total Impressions:", impressions)
print("Overall CTR:", round(ctr, 2), "%")

con.close()