import pyodbc
from Configs.config import CONNECTION_STRING

def run_sql_query_for_validation(run_sql_query):
    with pyodbc.connect(CONNECTION_STRING) as conn :
        with conn.cursor() as cursor :
            cursor.execute(run_sql_query)
            return cursor.fetchall()


