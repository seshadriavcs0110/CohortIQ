from pathlib import Path

from analytics.sql_executor import SQLExecutor

executor = SQLExecutor()

print("=" * 60)
print("Building Student Lifecycle Data Mart")
print("=" * 60)

sql_file = Path("sql") / "create_students_lifecycle.sql"

executor.execute_file(sql_file)

print("\nStudent Lifecycle Created Successfully\n")

print(
    executor.query("""
        SELECT COUNT(*) AS total_students
        FROM student_lifecycle
    """)
)

executor.close()

print("=" * 60)
print("Data Mart Ready")
print("=" * 60)