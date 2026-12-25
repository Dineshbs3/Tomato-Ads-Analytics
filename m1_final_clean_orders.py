import duckdb

con = duckdb.connect("tomato_ads.duckdb")

con.execute("""
CREATE OR REPLACE VIEW orders_final_clean AS

SELECT * EXCLUDE (row_num)
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY
                CASE WHEN customer_id IS NOT NULL
                     THEN 1 ELSE 0 END DESC,
                CASE WHEN city = 'Bengaluru'
                     THEN 1 ELSE 0 END DESC
        ) AS row_num
    FROM orders_clean
)
WHERE row_num = 1;
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicates
FROM orders_final_clean;
""").fetchone()

print("Final Clean Rows:", result[0])
print("Unique Order IDs:", result[1])
print("Remaining Duplicates:", result[2])

con.close()