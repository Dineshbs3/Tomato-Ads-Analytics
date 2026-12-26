
import duckdb

con = duckdb.connect("tomato_ads.duckdb", read_only=True)

W20_START = "2026-08-17"
W21_START = "2026-08-24"
END_DATE = "2026-08-31"

def report(title, query):
    print("\n" + "=" * 75)
    print(title)
    print("=" * 75)
    result = con.execute(query)
    columns = [x[0] for x in result.description]
    print(" | ".join(columns))
    for row in result.fetchall():
        print(" | ".join(str(x) for x in row))

# 1. Kolkata and all-India weekly GMV, orders, AOV
report("1. WEEK 20 vs WEEK 21 - GMV, ORDERS, AOV", f"""
WITH weekly AS (
    SELECT
        CASE WHEN city = 'Kolkata' THEN 'Kolkata'
             ELSE 'Other India' END AS geography,
        CASE WHEN CAST(DATE_TRUNC('week', order_ts) AS DATE)
                  = DATE '{W20_START}' THEN 'Week 20'
             ELSE 'Week 21' END AS week_name,
        SUM(items_value_inr) AS gmv,
        COUNT(*) AS delivered_orders,
        COUNT(DISTINCT restaurant_id) AS active_restaurants
    FROM orders_final_clean
    WHERE status = 'delivered'
      AND order_ts >= TIMESTAMP '{W20_START}'
      AND order_ts < TIMESTAMP '{END_DATE}'
    GROUP BY 1, 2
)
SELECT geography, week_name,
       ROUND(gmv, 2) AS gmv,
       delivered_orders,
       ROUND(gmv / NULLIF(delivered_orders, 0), 2) AS aov,
       active_restaurants
FROM weekly
ORDER BY geography, week_name;
""")

# 2. Kolkata daily trend
report("2. KOLKATA DAILY GMV AND ORDERS", f"""
SELECT
    CAST(order_ts AS DATE) AS order_date,
    COUNT(*) AS delivered_orders,
    ROUND(SUM(items_value_inr), 2) AS gmv,
    ROUND(AVG(items_value_inr), 2) AS aov
FROM orders_final_clean
WHERE city = 'Kolkata'
  AND status = 'delivered'
  AND order_ts >= TIMESTAMP '{W20_START}'
  AND order_ts < TIMESTAMP '{END_DATE}'
GROUP BY 1
ORDER BY 1;
""")

# 3. Kolkata traffic and session conversion proxy
report("3. KOLKATA TRAFFIC AND SESSION CONVERSION PROXY", f"""
WITH traffic AS (
    SELECT
        CASE WHEN date < DATE '{W21_START}' THEN 'Week 20'
             ELSE 'Week 21' END AS week_name,
        SUM(sessions) AS total_sessions
    FROM sessions
    WHERE city = 'Kolkata'
      AND date >= DATE '{W20_START}'
      AND date < DATE '{END_DATE}'
    GROUP BY 1
),
orders AS (
    SELECT
        CASE WHEN CAST(order_ts AS DATE) < DATE '{W21_START}'
             THEN 'Week 20' ELSE 'Week 21' END AS week_name,
        COUNT(*) AS delivered_orders,
        SUM(items_value_inr) AS gmv
    FROM orders_final_clean
    WHERE city = 'Kolkata'
      AND status = 'delivered'
      AND order_ts >= TIMESTAMP '{W20_START}'
      AND order_ts < TIMESTAMP '{END_DATE}'
    GROUP BY 1
)
SELECT t.week_name, t.total_sessions,
       COALESCE(o.delivered_orders, 0) AS delivered_orders,
       ROUND(100.0 * o.delivered_orders /
             NULLIF(t.total_sessions, 0), 3) AS session_to_order_pct,
       ROUND(o.gmv / NULLIF(o.delivered_orders, 0), 2) AS aov
FROM traffic t
LEFT JOIN orders o USING (week_name)
ORDER BY t.week_name;
""")

# 4. Kolkata platform-wise comparison
report("4. KOLKATA PLATFORM BREAKDOWN", f"""
WITH traffic AS (
    SELECT
        platform,
        CASE WHEN date < DATE '{W21_START}' THEN 'Week 20'
             ELSE 'Week 21' END AS week_name,
        SUM(sessions) AS sessions
    FROM sessions
    WHERE city = 'Kolkata'
      AND date >= DATE '{W20_START}'
      AND date < DATE '{END_DATE}'
    GROUP BY 1, 2
),
sales AS (
    SELECT
        platform,
        CASE WHEN CAST(order_ts AS DATE) < DATE '{W21_START}'
             THEN 'Week 20' ELSE 'Week 21' END AS week_name,
        COUNT(*) AS delivered_orders,
        SUM(items_value_inr) AS gmv
    FROM orders_final_clean
    WHERE city = 'Kolkata'
      AND status = 'delivered'
      AND order_ts >= TIMESTAMP '{W20_START}'
      AND order_ts < TIMESTAMP '{END_DATE}'
    GROUP BY 1, 2
)
SELECT t.platform, t.week_name, t.sessions,
       COALESCE(s.delivered_orders, 0) AS delivered_orders,
       ROUND(s.gmv, 2) AS gmv,
       ROUND(100.0 * s.delivered_orders /
             NULLIF(t.sessions, 0), 3) AS session_to_order_pct
FROM traffic t
LEFT JOIN sales s USING (platform, week_name)
ORDER BY t.platform, t.week_name;
""")

# 5. Kolkata cuisine-wise comparison
report("5. KOLKATA CUISINE BREAKDOWN", f"""
SELECT
    r.cuisine,
    CASE WHEN CAST(o.order_ts AS DATE) < DATE '{W21_START}'
         THEN 'Week 20' ELSE 'Week 21' END AS week_name,
    COUNT(*) AS delivered_orders,
    ROUND(SUM(o.items_value_inr), 2) AS gmv,
    ROUND(AVG(o.items_value_inr), 2) AS aov
FROM orders_final_clean o
JOIN restaurants r USING (restaurant_id)
WHERE o.city = 'Kolkata'
  AND o.status = 'delivered'
  AND o.order_ts >= TIMESTAMP '{W20_START}'
  AND o.order_ts < TIMESTAMP '{END_DATE}'
GROUP BY 1, 2
ORDER BY r.cuisine, week_name;
""")

# 6. Restaurants with largest GMV decline
report("6. RESTAURANT-LEVEL GMV CHANGE IN KOLKATA", f"""
WITH restaurant_week AS (
    SELECT
        restaurant_id,
        SUM(CASE WHEN CAST(order_ts AS DATE) < DATE '{W21_START}'
                 THEN items_value_inr ELSE 0 END) AS week20_gmv,
        SUM(CASE WHEN CAST(order_ts AS DATE) >= DATE '{W21_START}'
                 THEN items_value_inr ELSE 0 END) AS week21_gmv
    FROM orders_final_clean
    WHERE city = 'Kolkata'
      AND status = 'delivered'
      AND order_ts >= TIMESTAMP '{W20_START}'
      AND order_ts < TIMESTAMP '{END_DATE}'
    GROUP BY 1
)
SELECT r.restaurant_id, r.name, r.cuisine,
       ROUND(w.week20_gmv, 2) AS week20_gmv,
       ROUND(w.week21_gmv, 2) AS week21_gmv,
       ROUND(w.week21_gmv - w.week20_gmv, 2) AS gmv_change
FROM restaurant_week w
JOIN restaurants r USING (restaurant_id)
ORDER BY gmv_change ASC
LIMIT 15;
""")

# 7. Rain and festival context
report("7. KOLKATA WEATHER AND FESTIVAL CONTEXT", f"""
SELECT
    CASE WHEN date < DATE '{W21_START}' THEN 'Week 20'
         ELSE 'Week 21' END AS week_name,
    ROUND(SUM(rain_mm), 2) AS total_rain_mm,
    ROUND(AVG(rain_mm), 2) AS avg_daily_rain_mm,
    SUM(CASE WHEN is_festival THEN 1 ELSE 0 END) AS festival_days
FROM calendar
WHERE city = 'Kolkata'
  AND date >= DATE '{W20_START}'
  AND date < DATE '{END_DATE}'
GROUP BY 1
ORDER BY week_name;
""")

print("\nM4 ANALYSIS QUERIES COMPLETED.")
con.close()
