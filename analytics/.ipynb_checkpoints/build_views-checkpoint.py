from pathlib import Path

from analytics.sql_executor import SQLExecutor

executor = SQLExecutor()

print("="*60)
print("Building SQL Views")
print("="*60)

for file in sorted(Path("sql/views").glob("*.sql")):
    executor.execute_file(file)

print("="*60)
print("Completed")
print("="*60)

executor.close()