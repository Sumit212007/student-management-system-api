import sqlite3

def get_db():
    connection = sqlite3.connect("students.db", check_same_thread=False)
    try:
        yield connection # yield hands that connection to your route.
    finally:
        connection.close()

init_connection = sqlite3.connect("students.db",check_same_thread=False)

cursor = init_connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
    )
""")

init_connection.commit()

