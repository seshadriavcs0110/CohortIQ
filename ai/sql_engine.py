from utils.database import get_connection


class SQLEngine:

    def __init__(self):

        self.conn = get_connection()

    def execute(self, sql):

        return self.conn.execute(sql).fetchdf()

    def close(self):

        self.conn.close()