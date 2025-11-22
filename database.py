import sqlite3

connection = sqlite3.connect("feedback.db")
cursor = connection.cursor()

cmd = """
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT NOT NULL,
    usn varchar(10) NOT NULL,
    contact varchar(10) NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()

cmd = "INSERT INTO feedback (fullname, usn, contact, email, message) VALUES (?, ?, ?, ?, ?)"
#cursor.execute(cmd,('Riston Crasta', '4MW23AD035', '9606721573','ristonrcrasta@gmail.com','Great Work!'))
cursor.execute(cmd,('Shreekiran Bhat', '4MW23AD044', '1234567890','shreekiranbhat@gmail.com',' Excellent Service!'))
cursor.execute(cmd,('Sathwik Bhat', '4MW23AD039', '9876543210','sathwikbhat@gmail.com',' Very Helpful!'))
connection.commit()

f = cursor.execute("SELECT * FROM feedback").fetchall()
print(f)

connection.close()
