from m6_ai_analyst.sql_engine import run_read_only_query
from m6_ai_analyst.tests.test_questions import test_questions
query = """
SELECT city, COUNT(*) AS delivered_orders
FROM fact_orders
WHERE status = 'delivered'
GROUP BY city
ORDER BY delivered_orders DESC
LIMIT 1
"""
result = run_read_only_query(query)
print("Test Question:", test_questions[0])
print("\nDatabase Result:")
print(result.to_string(index=False))
