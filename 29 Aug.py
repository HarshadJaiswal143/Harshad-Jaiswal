import sqlite3

conn = sqlite3.connect("School.db")

cursor = conn.cursor()
cursor.execute("DROP TABLE Students")

cursor.execute('''
               CREATE TABLE IF NOT EXISTS Students (
                   id INTEGER PRIMARY KEY,
                   name VARCHAR(50),
                   age INTEGER,
                   grade VARCHAR(1)
               )
               ''')
cursor.execute("INSERT INTO Students"
               "(id, name, age, grade) VALUES (?, ?, ?, ?)",
               (2, "Harshad Dai", 29, "A"))

conn.commit()

cursor.execute("SELECT * FROM Students")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.close()
conn.close()

