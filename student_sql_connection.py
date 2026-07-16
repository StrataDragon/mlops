import sqlite3

def get_student_connection():

    try:

        connection = sqlite3.connect("student.db")

        cursor = connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS student(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            department TEXT,
            mentor TEXT
        )
        """)

        connection.commit()
        cursor.close()

        return connection

    except sqlite3.Error as e:
        print("Database Connection Failed")
        print(e)
        return None