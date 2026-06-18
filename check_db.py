import sqlite3
import os

db_path = os.path.abspath("db/budget.db")

print("CHECK DB PATH:", db_path)

conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row

cursor = conn.execute("SELECT * FROM transactions")
rows = cursor.fetchall()

print("TOTAL:", len(rows))
for r in rows:
    print(r)