import streamlit as st
import requests
import re
import plotly.express as px
from m6_ai_analyst.sql_engine import run_read_only_query
st.set_page_config(
    page_title="Tomato Ads AI Analyst",
    page_icon="🍅",
    layout="wide"
)
st.title("🍅 Tomato Ads AI Analyst")
st.write("Ask business questions in simple English.")
question = st.text_input(
    "Enter your business question",
    placeholder="Which campaign has the highest ad spend?"
)
if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        schema = """
Available DuckDB tables and columns:
fact_orders:
order_id, restaurant_id, customer_id, city, order_ts,
platform, app_version, payment_method, items_value_inr,
delivery_fee_inr, discount_inr, status
fact_ad_clicks:
click_id, restaurant_id, customer_id, click_ts,
campaign_id, cost_inr, platform
fact_ad_impressions:
campaign_id, date, impressions, viewable_impressions
fact_sessions:
city, date, platform, app_version, sessions
dim_campaigns:
campaign_id, restaurant_id, start_date, end_date,
cpc_bid_inr, daily_budget_inr, objective
dim_restaurants:
restaurant_id, name, city, cuisine, rating,
avg_item_price, onboarded_at
dim_date:
date, year, month, week
dim_city:
city
calendar:
date, city, rain_mm, is_festival, festival_name
city_date_context:
date, city, rain_mm, is_festival, festival_name
Use fact tables for business analysis.
Use dimension tables only when additional descriptive information is needed.
Use only the listed tables and columns.
Avoid duplicate raw and cleaned tables.
Use read-only SELECT queries only.
Do not invent columns or metrics.
Use status filtering ONLY on fact_orders. Never use status on fact_ad_clicks, fact_ad_impressions, or fact_sessions. fact_ad_clicks rows represent clicks already, so do not filter by click status. For ad spend use SUM(cost_inr) grouped by campaign_id from fact_ad_clicks. Do not add status filters to ad spend queries.
For total GMV, use SUM(items_value_inr) with status = 'delivered'.
For ad spend, use SUM(cost_inr) from fact_ad_clicks.
For impressions, use SUM(impressions) from fact_ad_impressions.
Return only one SQL query without markdown.
"""
        prompt = f"""
You are a professional Tomato Ads Business Data Analyst.
{schema}
Business question: {question}
Generate the correct DuckDB SQL query:
"""
        try:
            with st.spinner("AI is generating SQL..."):
                api_key = st.secrets["GROQ_API_KEY"]
                response = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "openai/gpt-oss-20b",
                        "messages": [
                            {"role": "user", "content": prompt}
                        ],
                        "temperature": 0
                    },
                    timeout=180
                )
                response.raise_for_status()
                sql = response.json()["choices"][0]["message"]["content"].strip()
                sql = re.sub(
                    r"```sql|```",
                    "",
                    sql,
                    flags=re.IGNORECASE
                ).strip()
            st.subheader("Generated SQL")
            st.code(sql, language="sql")
            with st.spinner("Executing database query..."):
                result = run_read_only_query(sql)
            st.subheader("Answer")
            if result.empty:
                st.info("No records found.")
            else:
                st.dataframe(result, width="stretch")
                if len(result.columns) >= 2:
                    numeric_columns = result.select_dtypes(
                        include="number"
                    ).columns.tolist()
                    if numeric_columns:
                        chart = px.bar(
                            result,
                            x=result.columns[0],
                            y=numeric_columns[0],
                            title="Tomato Ads Business Analysis",
                            text=numeric_columns[0]
                        )
                        st.subheader("Chart")
                        st.plotly_chart(chart, width="stretch")
        except Exception as error:
            st.error(f"Unable to generate answer: {error}")


