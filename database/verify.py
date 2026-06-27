from utils.database import get_connection

con = get_connection()

print(con.execute("SHOW TABLES").fetchdf())

print(con.execute("SELECT COUNT(*) FROM admissions").fetchdf())

print(con.execute("SELECT * FROM admissions LIMIT 5").fetchdf())

con.close()