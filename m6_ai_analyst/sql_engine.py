from pathlib import Path
import tempfile
import duckdb
import sqlglot
from sqlglot import exp
DB_PATH = Path(__file__).resolve().parent.parent / "tomato_ads.duckdb"
TEMP_PATH = Path(tempfile.gettempdir()) / "duckdb_temp"
TEMP_PATH.mkdir(parents=True, exist_ok=True)
ALLOWED_TABLES = {
    "fact_orders", "fact_ad_clicks", "fact_ad_impressions",
    "fact_sessions", "dim_campaigns", "dim_restaurants",
    "dim_date", "dim_city", "calendar", "city_date_context"
}
def validate_sql(query):
    try:
        statements = sqlglot.parse(query, read="duckdb")
        if len(statements) != 1 or statements[0] is None:
            return False, "Only one SQL statement is allowed."
        tree = statements[0]
        if not isinstance(tree, (exp.Select, exp.Union)):
            return False, "Only SELECT queries are allowed."
        for node in tree.walk():
            if isinstance(node, (exp.Insert, exp.Update, exp.Delete,
                                 exp.Drop, exp.Create, exp.Alter,
                                 exp.Command, exp.Copy)):
                return False, "Write or administrative SQL is blocked."
        tables = {table.name.lower() for table in tree.find_all(exp.Table)}
        if not tables.issubset(ALLOWED_TABLES):
            return False, f"Table not allowed: {tables - ALLOWED_TABLES}"
        return True, "SQL validated successfully."
    except Exception as error:
        return False, f"Invalid SQL: {error}"
def run_read_only_query(query):
    valid, message = validate_sql(query)
    if not valid:
        raise ValueError(message)
    connection = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        connection.execute("SET memory_limit='512MB'")
        connection.execute("SET threads=1")
        connection.execute(f"SET temp_directory='{TEMP_PATH.as_posix()}'")
        return connection.execute(query).df()
    finally:
        connection.close()
