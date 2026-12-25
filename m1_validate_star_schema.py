import duckdb

con = duckdb.connect("tomato_ads.duckdb")

views = [
    "dim_restaurants",
    "dim_campaigns",
    "dim_city",
    "dim_date",
    "fact_orders",
    "fact_ad_clicks",
    "fact_ad_impressions",
    "fact_sessions",
    "city_date_context"
]

print("STAR SCHEMA VALIDATION")
print("----------------------")

for view in views:
    result = con.execute(
        f"SELECT COUNT(*) FROM {view}"
    ).fetchone()[0]

    print(view, ":", result, "rows")

con.close()