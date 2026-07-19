import sqlite3

connection = sqlite3.connect("database/study_assistant.db")
cursor = connection.cursor()

try:

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS generated_quizzes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            topic TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            question_count INTEGER NOT NULL,
            questions_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    connection.commit()

    print("Generated quizzes table created successfully!")

except sqlite3.Error as error:

    connection.rollback()
    print(f"Database error: {error}")
    raise

finally:

    connection.close()