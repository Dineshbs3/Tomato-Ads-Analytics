import requests
import re
from m6_ai_analyst.sql_engine import run_read_only_query
question = input("\nAsk your business question: ")
prompt = f"""
You are a DuckDB SQL expert.
Database table: fact_orders
Columns:
order_id, restaurant_id, customer_id, city, order_ts,
platform, app_version, payment_method, items_value_inr,
delivery_fee_inr, discount_inr, status
Generate only one valid DuckDB SELECT SQL query.

IMPORTANT SQL RULES:
Example:
Question: Which city has the highest number of delivered orders?

SQL:
SELECT city, COUNT(*) AS delivered_orders
FROM fact_orders
WHERE status = 'delivered'
GROUP BY city
ORDER BY delivered_orders DESC
LIMIT 1;

The SELECT statement must include the COUNT(*) result.
1. Generate SQL based only on the user's question.
2. For city-wise order count, SELECT city, COUNT(*) AS order_count.
3. For city-wise delivered order count, SELECT city, COUNT(*) AS delivered_orders and add WHERE status = 'delivered'.
4. Use GROUP BY city when counting by city.
5. Do not SELECT unnecessary columns.
6. Do not use SELECT *.
7. Never mix COUNT(*) with individual columns unless they are grouped.
8. Do not add delivered filter unless the user asks for delivered orders.
9. Return only SQL. No explanation or markdown.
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
