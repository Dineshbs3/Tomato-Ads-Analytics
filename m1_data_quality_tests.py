
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

tests = {
    "Orders - Unique order_id": """
        SELECT COUNT(*) - COUNT(DISTINCT order_id)
        FROM orders
    """,

    "Clicks - Unique click_id": """
        SELECT COUNT(*) - COUNT(DISTINCT click_id)
        FROM ad_clicks
    """,

    "Restaurants - Unique restaurant_id": """
        SELECT COUNT(*) - COUNT(DISTINCT restaurant_id)
        FROM restaurants
    """,

    "Campaigns - Unique campaign_id": """
        SELECT COUNT(*) - COUNT(DISTINCT campaign_id)
        FROM campaigns
    """,

    "Orders - Missing order_id": """
        SELECT COUNT(*)
        FROM orders
        WHERE order_id IS NULL
    """,

    "Clicks - Missing click_id": """
        SELECT COUNT(*)
        FROM ad_clicks
        WHERE click_id IS NULL
    """,

    "Invalid restaurant relationship": """
        SELECT COUNT(*)
        FROM ad_clicks a
        LEFT JOIN restaurants r
            ON a.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """,

    "Invalid campaign relationship": """
        SELECT COUNT(*)
        FROM ad_clicks a
        LEFT JOIN campaigns c
            ON a.campaign_id = c.campaign_id
        WHERE c.campaign_id IS NULL
    """
}

for test_name, query in tests.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "FAIL"

    print(test_name, ":", status, "| Issues:", result)

con.close()
