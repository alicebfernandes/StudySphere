import sqlite3

connection = sqlite3.connect("database/study_assistant.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT name, sql
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

for table_name, table_sql in tables:

    print("\n" + "=" * 60)
    print("TABLE:", table_name)
    print("=" * 60)

    print(table_sql)

    cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')

    print("Total records:", cursor.fetchone()[0])

connection.close()