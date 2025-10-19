import sqlite3

conn = sqlite3.connect("smartstudy.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM subjects")
rows = cursor.fetchall()

print("📘 Subjects in database:")
for row in rows:
    print(row)

conn.close()
