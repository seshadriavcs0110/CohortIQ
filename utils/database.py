import duckdb

from config import DATABASE_FILE

def get_connection():

    return duckdb.connect(str(DATABASE_FILE))