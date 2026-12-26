import requests
import re
import pandas as pd
from m6_ai_analyst.sql_engine import run_read_only_query
from m6_ai_analyst.tests.test_questions import test_questions
MODEL = "qwen2.5:1.5b"
results = []
for i, question in enumerate(test_questions, start=1):
    print(f"\nTesting {i}/20: {question}")
    sql = ""
    status = "Failed"
    answer = ""
    prompt = f"""
You are an expert DuckDB SQL analyst.
Use only fact_orders.
Columns:
order_id, restaurant_id, customer_id, city, order_ts,
platform, app_version, payment_method, items_value_inr,
delivery_fee_inr, discount_inr, status
Rules:
- Generate exactly one SELECT query.
- Use status = 'delivered' only when the question asks for delivered orders.
- Use COUNT(DISTINCT customer_id) for unique customers.
- Use SUM(items_value_inr) for GMV.
- Use AVG(items_value_inr) for average order value.
- Never invent columns.
- Return SQL only, without markdown.
Question: {question}
"""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )
        response.raise_for_status()
        sql = response.json()["response"].strip()
        sql = re.sub(r"```sql|```", "", sql, flags=re.IGNORECASE).strip()
        result = run_read_only_query(sql)
        status = "Executed"
        answer = result.to_string(index=False)
    except Exception as error:
        answer = str(error)
    results.append({
        "question_id": i,
        "question": question,
        "generated_sql": sql,
        "execution_status": status,
        "answer": answer
    })
    print("Status:", status)
    print("Answer:", answer)
df = pd.DataFrame(results)
df.to_csv("m6_ai_analyst/tests/test_results.csv", index=False)
print("\nTesting completed!")
print(df["execution_status"].value_counts())
