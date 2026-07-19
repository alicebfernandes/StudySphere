import sqlite3

# Connect to database
connection = sqlite3.connect("database/study_assistant.db")

# Create cursor
cursor = connection.cursor()

# Create Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

print("Users table created successfully!")


# Create Assignments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    course TEXT NOT NULL,
    due_date TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
""")

connection.commit()
connection.close()