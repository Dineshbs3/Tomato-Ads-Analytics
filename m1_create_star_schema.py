import duckdb

con = duckdb.connect("tomato_ads.duckdb")

# 1. Restaurant Dimension
con.execute("""
CREATE OR REPLACE VIEW dim_restaurants AS
SELECT DISTINCT *
FROM restaurants;
""")

# 2. Campaign Dimension
con.execute("""
CREATE OR REPLACE VIEW dim_campaigns AS
SELECT DISTINCT *
FROM campaigns;
""")

# 3. City Dimension
con.execute("""
CREATE OR REPLACE VIEW dim_city AS
SELECT city FROM restaurants
UNION
SELECT city FROM orders_final_clean
UNION
SELECT city FROM sessions
UNION
SELECT city FROM calendar;
""")

# 4. Date Dimension
con.execute("""
CREATE OR REPLACE VIEW dim_date AS
SELECT DISTINCT date_value AS date,
       EXTRACT(YEAR FROM date_value) AS year,
       EXTRACT(MONTH FROM date_value) AS month,
       EXTRACT(WEEK FROM date_value) AS week
FROM (
    SELECT CAST(order_ts AS DATE) AS date_value
    FROM orders_final_clean

    UNION
    SELECT CAST(click_ts AS DATE)
    FROM ad_clicks

    UNION
    SELECT CAST(date AS DATE)
    FROM ad_impressions

    UNION
    SELECT CAST(date AS DATE)
    FROM sessions

    UNION
    SELECT CAST(date AS DATE)
    FROM calendar
);
""")

# 5. Fact Orders
con.execute("""
CREATE OR REPLACE VIEW fact_orders AS
SELECT *
FROM orders_final_clean;
""")

# 6. Fact Ad Clicks
con.execute("""
CREATE OR REPLACE VIEW fact_ad_clicks AS
SELECT *
FROM ad_clicks;
""")

# 7. Fact Ad Impressions
con.execute("""
CREATE OR REPLACE VIEW fact_ad_impressions AS
SELECT *
FROM ad_impressions;
""")

# 8. Fact Sessions
con.execute("""
CREATE OR REPLACE VIEW fact_sessions AS
SELECT *
FROM sessions;
""")

# 9. City-Date Context
con.execute("""
CREATE OR REPLACE VIEW city_date_context AS
SELECT *
FROM calendar;
""")

print("Star Schema models created successfully!")

con.close()