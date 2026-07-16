from sql import execute_query
from mentor_assignment import assign_mentor


def create_student():

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    department = input("Enter Department: ")
    fees = int(input("Enter Student Fees: "))

    required_experience = int(
        input("Enter Required Mentor Experience: ")
    )

    mentor = assign_mentor(department, required_experience)

    if mentor is None:
        print("No Suitable Mentor Found.")
        return

    query = f"""
    INSERT INTO student(id,name,age,department,mentor,fees)
    VALUES(
        {student_id},
        '{name}',
        {age},
        '{department}',
        '{mentor}',
        {fees}
    )
    """

    result = execute_query(query, "student")

    if result:
        print("Student Added Successfully")
        print("Assigned Mentor :", mentor)


def view_student():

    query = "SELECT * FROM student"

    rows = execute_query(query, "student")

    if rows is None:
        return None

    if len(rows) == 0:
        print("No Student Records Found.")
        return []

    print("\n========== Student Details ==========")

    for row in rows:

        print("----------------------------")
        print("Student ID :", row[0])
        print("Name       :", row[1])
        print("Age        :", row[2])
        print("Department :", row[3])
        print("Mentor     :", row[4])
        print("Fees       :", row[5])

    return rows


def update_student():

    student_id = int(input("Enter Student ID to Update: "))

    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    department = input("Enter New Department: ")
    fees = int(input("Enter New Fees: "))

    required_experience = int(
        input("Enter Required Mentor Experience: ")
    )

    mentor = assign_mentor(department, required_experience)

    if mentor is None:
        print("No Suitable Mentor Found.")
        return

    query = f"""
    UPDATE student
    SET
        name='{name}',
        age={age},
        department='{department}',
        mentor='{mentor}',
        fees={fees}
    WHERE id={student_id}
    """

    result = execute_query(query, "student")

    if result:
        print("Student Updated Successfully")
        print("Assigned Mentor :", mentor)
    else:
        print("Student Not Found")


def delete_student():

    student_id = int(input("Enter Student ID to Delete: "))

    query = f"""
    DELETE FROM student
    WHERE id={student_id}
    """

    result = execute_query(query, "student")

    if result:
        print("Student Deleted Successfully")
    else:
        print("Student Not Found")