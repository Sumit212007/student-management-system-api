import sqlite3

# create a database
connection = sqlite3.connect("students.db", check_same_thread=False)

# cursor to run command 
cursor = connection.cursor()

# create a table command
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

# SAVE CHANGES
connection.commit()

# check 
print("Table connected Successfully")
