import requests
import re
from m6_ai_analyst.sql_engine import run_read_only_query
question = input("\nAsk your business question: ").strip()
prompt = f"""
You are an expert DuckDB SQL analyst.
Database table: fact_orders
Columns:
order_id, restaurant_id, customer_id, city, order_ts,
platform, app_version, payment_method, items_value_inr,
delivery_fee_inr, discount_inr, status
Generate exactly ONE DuckDB SELECT query.
STRICT BUSINESS RULES:
1. Total number of orders:
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM fact_orders;
2. Number of delivered orders:
SELECT COUNT(DISTINCT order_id) AS delivered_orders
FROM fact_orders
WHERE status = 'delivered';
3. Number of cancelled orders:
SELECT COUNT(DISTINCT order_id) AS cancelled_orders
FROM fact_orders
WHERE status = 'cancelled';
4. City with highest delivered orders:
SELECT city, COUNT(DISTINCT order_id) AS delivered_orders
FROM fact_orders
WHERE status = 'delivered'
GROUP BY city
ORDER BY delivered_orders DESC
LIMIT 1;
5. City with lowest delivered orders:
SELECT city, COUNT(DISTINCT order_id) AS delivered_orders
FROM fact_orders
WHERE status = 'delivered'
GROUP BY city
ORDER BY delivered_orders ASC
LIMIT 1;
6. For city-wise order counts, use COUNT(DISTINCT order_id).
7. Use status filters only when the question asks for a specific order status.
8. Do not count customers when the question asks for orders.
9. Do not calculate GMV or revenue unless explicitly requested.
10. Do not return all cities when the question asks for highest or lowest.
11. Use only the fact_orders table and listed columns.
12. Return SQL only. No markdown or explanation.
Business question: {question}
SQL:
"""
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False
    },
    timeout=180
)
sql = response.json()["response"].strip()
sql = re.sub(r"```sql|```", "", sql, flags=re.IGNORECASE).strip()
print("\nGenerated SQL:")
print(sql)
try:
    result = run_read_only_query(sql)
    print("\nAnswer:")
    print(result.to_string(index=False))
except Exception as error:
    print("\nQuery blocked or failed:")
    print(error)
