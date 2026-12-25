import duckdb

con = duckdb.connect("tomato_ads.duckdb")

con.execute("""
CREATE OR REPLACE VIEW orders_clean AS
SELECT DISTINCT *
FROM orders;
""")

result = con.execute("""
SELECT
    (SELECT COUNT(*) FROM orders) AS original_rows,
    (SELECT COUNT(*) FROM orders_clean) AS clean_rows;
""").fetchone()

print("Original Rows:", result[0])
print("Clean Rows:", result[1])
print("Duplicates Removed:", result[0] - result[1])

con.close()