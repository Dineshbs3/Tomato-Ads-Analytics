import duckdb
import os
DB = "tomato_ads.duckdb"
OUT = "m5_powerbi_data"
os.makedirs(OUT, exist_ok=True)
con = duckdb.connect(DB, read_only=True)
exports = {
    "dim_restaurants": """
        SELECT * FROM dim_restaurants
    """,
    "dim_campaigns": """
        SELECT * FROM dim_campaigns
    """,
    "dim_date": """
        SELECT * FROM dim_date
    """,
    "fact_orders": """
        SELECT *,
               CAST(order_ts AS DATE) AS order_date
        FROM fact_orders
    """,
    "fact_ad_clicks": """
        SELECT *,
               CAST(click_ts AS DATE) AS click_date
        FROM fact_ad_clicks
    """,
    "fact_ad_impressions": """
        SELECT
            i.campaign_id,
            i.date,
            i.impressions,
            i.viewable_impressions,
            c.restaurant_id,
            r.city,
            r.cuisine
        FROM fact_ad_impressions i
        LEFT JOIN dim_campaigns c
            ON i.campaign_id = c.campaign_id
        LEFT JOIN dim_restaurants r
            ON c.restaurant_id = r.restaurant_id
    """,
    "fact_sessions": """
        SELECT * FROM fact_sessions
    """,
    "fact_attributed_orders": """
        WITH RankedOrders AS (
            SELECT
                c.click_id,
                c.campaign_id,
                c.restaurant_id,
                c.customer_id,
                c.click_ts,
                o.order_id,
                o.order_ts,
                CAST(o.order_ts AS DATE) AS order_date,
                CAST(c.click_ts AS DATE) AS click_date,
                o.city,
                o.items_value_inr AS attributed_revenue_inr,
                ROW_NUMBER() OVER (
                    PARTITION BY o.order_id
                    ORDER BY c.click_ts DESC
                ) AS rn
            FROM fact_ad_clicks c
            JOIN fact_orders o
                ON c.customer_id = o.customer_id
                AND c.restaurant_id = o.restaurant_id
            WHERE o.order_ts > c.click_ts
              AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
              AND o.status = 'delivered'
        )
        SELECT *
        FROM RankedOrders
        WHERE rn = 1
    """
}
print("\nM5 POWER BI DATA EXPORT")
print("-----------------------")
for name, query in exports.items():
    df = con.execute(query).fetchdf()
    path = os.path.join(OUT, name + ".csv")
    df.to_csv(path, index=False)
    print(f"{name}.csv : {len(df):,} rows")
revenue = con.execute("""
    WITH RankedOrders AS (
        SELECT
            o.order_id,
            o.items_value_inr,
            ROW_NUMBER() OVER (
                PARTITION BY o.order_id
                ORDER BY c.click_ts DESC
            ) AS rn
        FROM fact_ad_clicks c
        JOIN fact_orders o
            ON c.customer_id = o.customer_id
            AND c.restaurant_id = o.restaurant_id
        WHERE o.order_ts > c.click_ts
          AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
          AND o.status = 'delivered'
    )
    SELECT SUM(items_value_inr)
    FROM RankedOrders
    WHERE rn = 1
""").fetchone()[0]
spend = con.execute("""
    SELECT SUM(cost_inr) FROM fact_ad_clicks
""").fetchone()[0]
print("\nVALIDATION")
print("Attributed Revenue:", round(revenue, 2))
print("Ad Spend:", round(spend, 2))
print("Attributed ROAS:", round(revenue / spend, 2), "x")
con.close()
print("\nM5 EXPORT COMPLETED")
