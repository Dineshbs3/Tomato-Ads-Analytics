import duckdb

con = duckdb.connect("tomato_ads.duckdb")

tests = {
    "Orders - Invalid restaurant ID": """
        SELECT COUNT(*)
        FROM orders_clean o
        LEFT JOIN restaurants r
        ON o.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """,

    "Clicks - Invalid restaurant ID": """
        SELECT COUNT(*)
        FROM ad_clicks a
        LEFT JOIN restaurants r
        ON a.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """,

    "Clicks - Invalid campaign ID": """
        SELECT COUNT(*)
        FROM ad_clicks a
        LEFT JOIN campaigns c
        ON a.campaign_id = c.campaign_id
        WHERE c.campaign_id IS NULL
    """,

    "Campaigns - Invalid restaurant ID": """
        SELECT COUNT(*)
        FROM campaigns c
        LEFT JOIN restaurants r
        ON c.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """
}

for name, query in tests.items():
    count = con.execute(query).fetchone()[0]
    status = "PASS" if count == 0 else "FAIL"
    print(name, ":", status, "| Issues:", count)

con.close()