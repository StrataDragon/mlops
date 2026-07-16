import sqlite3
import math

# Connect to databases
student_conn = sqlite3.connect("student.db")
employee_conn = sqlite3.connect("employee.db")

student_cursor = student_conn.cursor()
employee_cursor = employee_conn.cursor()

# Get all departments from the student table
student_cursor.execute("SELECT DISTINCT department FROM student")
departments = student_cursor.fetchall()

MAX_STUDENTS_PER_MENTOR = 20

print("\n----- Mentor Requirement Analysis -----\n")

for dept in departments:

    department = dept[0]

    # Count students
    student_cursor.execute(
        "SELECT COUNT(*) FROM student WHERE department=?",
        (department,)
    )
    total_students = student_cursor.fetchone()[0]

    # Count mentors/employees
    employee_cursor.execute(
        "SELECT COUNT(*) FROM employee WHERE department=?",
        (department,)
    )
    total_mentors = employee_cursor.fetchone()[0]

    print("Department:", department)
    print("Students :", total_students)
    print("Mentors  :", total_mentors)

    if total_mentors == 0:
        print("Recommendation: No mentors available. Hire mentors immediately.\n")
        continue

    ratio = total_students / total_mentors
    print("Students per Mentor:", round(ratio, 2))

    required = math.ceil(total_students / MAX_STUDENTS_PER_MENTOR)
    extra = required - total_mentors

    if extra > 0:
        print("Recommendation: Hire", extra, "more mentor(s).\n")
    else:
        print("Recommendation: Current number of mentors is sufficient.\n")

student_conn.close()
employee_conn.close()