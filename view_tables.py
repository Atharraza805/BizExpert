import sqlite3

conn = sqlite3.connect('d:/MIS_PROJECT/backend/bizexpert.db')
cur = conn.cursor()

cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")
tables = [row[0] for row in cur.fetchall()]

print("\n" + "="*55)
print("  BIZEXPERT DATABASE TABLES (backend/bizexpert.db)")
print("="*55)

for i, table in enumerate(tables, 1):
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    count = cur.fetchone()[0]
    print(f" {i:2d}. {table:<25} : {count:>4} records")

print("="*55 + "\n")
conn.close()

