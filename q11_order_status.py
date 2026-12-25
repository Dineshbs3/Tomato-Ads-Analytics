
import duckdb

con = duckdb.connect("tomato_ads.duckdb")

result = con.execute("""
SELECT
    COUNT(*) AS total_orders,

    SUM(CASE
        WHEN status = 'cancelled' THEN 1
        ELSE 0
    END) AS cancelled_orders,

    SUM(CASE
        WHEN status = 'payment_failed' THEN 1
        ELSE 0
    END) AS payment_failed_orders,

    ROUND(
        SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS cancellation_share,

    ROUND(
        SUM(CASE WHEN status = 'payment_failed' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS payment_failed_share

FROM orders_final_clean;
""").fetchone()

print("Total Orders:", result[0])
print("Cancelled Orders:", result[1])
print("Payment Failed Orders:", result[2])
print("Cancellation Share:", result[3], "%")
print("Payment Failed Share:", result[4], "%")

con.close()

