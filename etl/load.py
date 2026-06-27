from utils.database import get_connection


class DuckDBLoader:

    def __init__(self):

        self.con = get_connection()

    def load(self, dataframe_dict):

        for table_name, df in dataframe_dict.items():

            print(f"Creating table {table_name}")

            self.con.register("temp_df", df)

            self.con.execute(f"""

                CREATE OR REPLACE TABLE {table_name}

                AS

                SELECT *

                FROM temp_df

            """)

            print(f"{table_name} loaded")

    def show_tables(self):

        tables = self.con.execute(

            "SHOW TABLES"

        ).fetchdf()

        print(tables)

    def close(self):

        self.con.close()