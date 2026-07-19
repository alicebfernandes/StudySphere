import sqlite3

connection = sqlite3.connect("database/study_assistant.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM users")

rows = cursor.fetchall()

print(rows)

connection.close()