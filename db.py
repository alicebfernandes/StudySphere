import sqlite3
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"

DATABASE_PATH = DATABASE_DIR / "study_assistant.db"


def get_db_connection():

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    # Enable foreign key enforcement
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        connection.execute("BEGIN")

        # Student accounts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Assignment tracker
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                course TEXT NOT NULL,
                due_date TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                user_id INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Study planner
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course TEXT NOT NULL,
                topic TEXT NOT NULL,
                study_date TEXT NOT NULL,
                duration INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Flashcards
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS flashcards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course TEXT NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                user_id INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # AI-generated quizzes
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

        # Quiz attempts and results
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                date_taken TEXT NOT NULL,
                user_id INTEGER NOT NULL,
                generated_quiz_id INTEGER,
                answers_json TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (generated_quiz_id)
                    REFERENCES generated_quizzes(id)
            )
        """)

        # Check for duplicate email addresses
        cursor.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT LOWER(email)
                FROM users
                GROUP BY LOWER(email)
                HAVING COUNT(*) > 1
            )
        """)

        duplicate_groups = cursor.fetchone()[0]

        if duplicate_groups > 0:

            raise ValueError(
                "Duplicate email addresses exist. "
                "Resolve them before continuing."
            )

        # Enforce case-insensitive email uniqueness
        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_users_email_unique
            ON users(LOWER(email))
        """)

        # Improve user-specific database queries
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_assignments_user
            ON assignments(user_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_sessions_user
            ON study_sessions(user_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_flashcards_user
            ON flashcards(user_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_quizzes_user
            ON generated_quizzes(user_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_results_user
            ON quiz_results(user_id)
        """)

        # Check existing foreign key relationships
        cursor.execute("PRAGMA foreign_key_check")

        violations = cursor.fetchall()

        if violations:

            raise ValueError(
                f"Found {len(violations)} foreign key violations."
            )

        connection.commit()

        print("StudySphere database initialized successfully.")

    except (sqlite3.Error, ValueError):

        connection.rollback()

        raise

    finally:

        connection.close()


if __name__ == "__main__":

    initialize_database()