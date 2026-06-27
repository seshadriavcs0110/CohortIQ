from pathlib import Path

from utils.database import get_connection


class SQLExecutor:

    def __init__(self):
        self.conn = get_connection()

    def execute_file(self, sql_file):

        sql_path = Path(sql_file)

        with open(sql_path, "r", encoding="utf-8") as f:
            sql = f.read()

        queries = [q.strip() for q in sql.split(";") if q.strip()]

        results = []

        for query in queries:
            try:
                df = self.conn.execute(query).fetchdf()
                results.append(df)
            except Exception:
                # CREATE VIEW / CREATE TABLE won't return a dataframe
                self.conn.execute(query)

        print(f"✓ Executed {sql_path.name}")

        return results

    def query(self, sql):
        return self.conn.execute(sql).fetchdf()

    def close(self):
        self.conn.close()