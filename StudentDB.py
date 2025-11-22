import sqlite3

connection = sqlite3.connect("studentDB.db")
cursor = connection.cursor()

cmd = """
CREATE TABLE IF NOT EXISTS feedback (
    usn varchar(10) PRIMARY KEY,
    fullname TEXT NOT NULL,
    branch TEXT NOT NULL,
    semester INTEGER NOT NULL,
    cgpa REAL NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()

cmd = "INSERT INTO feedback (usn, fullname, branch, semester, cgpa) VALUES (?, ?, ?, ?, ?)"
cursor.execute(cmd,('4MW23AD012', 'Riston Crasta', 'Computer Science', 5, 8.5))
cursor.execute(cmd,('4MW23AD045', 'Shreekiran Bhat', 'Information Technology', 5, 8.7))
cursor.execute(cmd,('4MW23AD038', 'Sathwik Bhat', 'Electronics', 5, 8.3))
connection.commit()

f = cursor.execute("SELECT * FROM feedback").fetchall()
print(f)

r = cursor.execute("SELECT fullname, cgpa FROM feedback WHERE branch = ?", ('Computer Science',)).fetchall()
print(r)

connection.close()
