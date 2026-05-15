import sqlite3, json

conn = sqlite3.connect(r"C:\Users\32416\IdeaProjects\PythonProject\RAG项目实例\chroma_db\chroma.sqlite")
cur = conn.cursor()

# 查所有表
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cur.fetchall()
print("所有表:", tables)

# 查每张表的内容
for (table,) in tables:
    print(f"\n=== {table} ===")
    cur.execute(f"SELECT * FROM {table} LIMIT 5")
    rows = cur.fetchall()
    for row in rows:
        print(row)

conn.close()