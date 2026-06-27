# utils/query.py

from utils.database import get_connection

def run_query(sql):
    conn = get_connection()
    df = conn.execute(sql).fetchdf()
    conn.close()
    return df