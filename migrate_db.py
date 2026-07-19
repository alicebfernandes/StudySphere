import sqlite3

DATABASE = "database/study_assistant.db"

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

tables = [
    "assignments",
    "study_sessions",
    "flashcards",
    "quiz_results"
]

try:
    for table in tables:

        cursor.execute(f"PRAGMA table_info({table})")

        columns = [
            column[1] for column in cursor.fetchall()
        ]

        if "user_id" not in columns:

            cursor.execute(f"""
                ALTER TABLE {table}
                ADD COLUMN user_id INTEGER
                REFERENCES users(id)
            """)

            print(f"Added user_id to {table}")

        else:
            print(f"{table} already has user_id")

    connection.commit()

    print("\nDatabase migration completed successfully.")

except sqlite3.Error as error:

    connection.rollback()
    print(f"Database error: {error}")
    raise

finally:

    connection.close()