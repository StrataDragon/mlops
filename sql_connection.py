import sqlite3

def get_connection():
    try:
        connection = sqlite3.connect("employee.db")

        cursor = connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS employee(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT,
            salary REAL,
            experience integer
        )
        """)

        connection.commit()
        cursor.close()

        return connection

    except sqlite3.Error as e:
        print("Database Connection Failed")
        print(e)
        return None