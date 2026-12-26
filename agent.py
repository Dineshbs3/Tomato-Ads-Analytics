
import requests
import re
from m6_ai_analyst.sql_engine import run_read_only_query

question = input("\nAsk your business question: ").strip()

prompt = f"""
You are an expert DuckDB SQL analyst.

AVAILABLE TABLES:

fact_orders:
order_id, restaurant_id, customer_id, city, order_ts,
platform, app_version, payment_method, items_value_inr,
delivery_fee_inr, discount_inr, status

fact_ad_clicks:
click_id, restaurant_id, customer_id, click_ts,
campaign_id, cost_inr, platform

RULES:
1. Use only the two tables listed above.
2. For total orders, use COUNT(DISTINCT order_id).
3. For delivered orders, filter status = 'delivered'.
4. For cancelled orders, filter status = 'cancelled'.
5. For highest delivered orders by city, group by city and sort DESC.
6. For campaign ad spend, use SUM(cost_inr) from fact_ad_clicks.
7. For highest campaign ad spend, group by campaign_id, sort DESC and LIMIT 1.
8. Never use campaign_ads.
9. Do not invent table names or column names.
10. Do not calculate campaign revenue because fact_orders has no campaign_id.
11. Generate exactly one SELECT query.
12. Return SQL only.
13. Always apply status filters before GROUP BY.
14. For delivered order payment method questions, use:
    SELECT payment_method, COUNT(DISTINCT order_id) AS delivered_orders
    FROM fact_orders
    WHERE status = 'delivered'
    GROUP BY payment_method
    ORDER BY delivered_orders DESC
    LIMIT 1.
15. Never use SUM(CASE WHEN status = 'delivered'...) as a replacement for WHERE status = 'delivered'.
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
