import duckdb
con = duckdb.connect("tomato_ads.duckdb")
result = con.execute("""
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM orders_final_clean
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY order_id;
""").fetchall()
print("FINAL CLEANED TABLE DUPLICATE CHECK")
print("-----------------------------------")
if len(result) == 0:
    print("PASS: No duplicate order IDs found.")
else:
    print("FAIL: Duplicate order IDs found.")
    for row in result:
        print(row)
con.close()
