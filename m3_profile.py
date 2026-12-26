
import duckdb

con = duckdb.connect("tomato_ads.duckdb", read_only=True)

queries = {
    "1. TREATMENT VS CONTROL": """
        WITH treated AS (
            SELECT DISTINCT restaurant_id FROM campaigns
        )
        SELECT
            CASE WHEN t.restaurant_id IS NOT NULL
                 THEN 'Treatment' ELSE 'Control' END AS group_name,
            COUNT(*) AS restaurant_count
        FROM restaurants r
        LEFT JOIN treated t
            ON r.restaurant_id = t.restaurant_id
        GROUP BY 1
        ORDER BY 1
    """,

    "2. CITY-WISE GROUP DISTRIBUTION": """
        WITH treated AS (
            SELECT DISTINCT restaurant_id FROM campaigns
        )
        SELECT
            r.city,
            CASE WHEN t.restaurant_id IS NOT NULL
                 THEN 'Treatment' ELSE 'Control' END AS group_name,
            COUNT(*) AS restaurant_count
        FROM restaurants r
        LEFT JOIN treated t
            ON r.restaurant_id = t.restaurant_id
        GROUP BY 1, 2
        ORDER BY 1, 2
    """,

    "3. CUISINE-WISE GROUP DISTRIBUTION": """
        WITH treated AS (
            SELECT DISTINCT restaurant_id FROM campaigns
        )
        SELECT
            r.cuisine,
            CASE WHEN t.restaurant_id IS NOT NULL
                 THEN 'Treatment' ELSE 'Control' END AS group_name,
            COUNT(*) AS restaurant_count
        FROM restaurants r
        LEFT JOIN treated t
            ON r.restaurant_id = t.restaurant_id
        GROUP BY 1, 2
        ORDER BY 1, 2
    """,

    "4. FIRST CAMPAIGN DATE DISTRIBUTION": """
        WITH first_campaign AS (
            SELECT restaurant_id, MIN(start_date) AS launch_date
            FROM campaigns
            GROUP BY restaurant_id
        )
        SELECT
            MIN(launch_date),
            MAX(launch_date),
            COUNT(*) AS treated_restaurants
        FROM first_campaign
    """,

    "5. CAMPAIGN DATE COVERAGE": """
        SELECT MIN(start_date), MAX(end_date),
               COUNT(*) AS total_campaigns
        FROM campaigns
    """,

    "6. ORDER DATE COVERAGE": """
        SELECT MIN(CAST(order_ts AS DATE)),
               MAX(CAST(order_ts AS DATE)),
               COUNT(*) AS total_orders
        FROM orders_final_clean
        WHERE status = 'delivered'
    """,

    "7. DAILY ORDER COVERAGE": """
        SELECT
            CAST(order_ts AS DATE) AS order_date,
            COUNT(*) AS delivered_orders,
            ROUND(SUM(items_value_inr), 2) AS daily_gmv
        FROM orders_final_clean
        WHERE status = 'delivered'
        GROUP BY 1
        ORDER BY 1
        LIMIT 10
    """,

    "8. CITY-DATE CONTEXT COVERAGE": """
        SELECT MIN(date), MAX(date), COUNT(*),
               COUNT(DISTINCT city)
        FROM city_date_context
    """
}

for title, sql in queries.items():
    print("\n==========", title, "==========")
    result = con.execute(sql)
    print([desc[0] for desc in result.description])
    for row in result.fetchall():
        print(row)

con.close()
