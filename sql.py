from sql_connection import get_connection
from student_sql_connection import get_student_connection


def execute_query(query, db="employee", values=None):

    if db == "employee":
        connection = get_connection()

    elif db == "student":
        connection = get_student_connection()

    else:
        print("Invalid Database")
        return None

    if connection is None:
        return None

    cursor = connection.cursor()

    try:

        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        if query.strip().upper().startswith("SELECT"):
            result = cursor.fetchall()

        else:
            connection.commit()
            result = cursor.rowcount

        return result

    except Exception as e:
        print("SQL Execution Failed")
        print(e)
        return None

    finally:
        cursor.close()
        connection.close()