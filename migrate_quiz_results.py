import sqlite3

connection = sqlite3.connect("database/study_assistant.db")
cursor = connection.cursor()

try:
    cursor.execute("PRAGMA table_info(quiz_results)")
    columns = [column[1] for column in cursor.fetchall()]

    if "generated_quiz_id" not in columns:
        cursor.execute("""
            ALTER TABLE quiz_results
            ADD COLUMN generated_quiz_id INTEGER
            REFERENCES generated_quizzes(id)
        """)

        print("Added generated_quiz_id column.")

    if "answers_json" not in columns:
        cursor.execute("""
            ALTER TABLE quiz_results
            ADD COLUMN answers_json TEXT
        """)

        print("Added answers_json column.")

    connection.commit()

    print("Quiz results migration completed successfully!")

except sqlite3.Error as error:
    connection.rollback()
    print(f"Database error: {error}")
    raise

finally:
    connection.close()