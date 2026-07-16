from sql import execute_query


def assign_mentor(department, required_experience):

    query = f"""
    SELECT *
    FROM employee
    WHERE department='{department}'
    AND experience >= {required_experience}
    ORDER BY experience ASC, id ASC
    """

    employees = execute_query(query, "employee")

    if not employees:
        return None

    assigned_mentor = None
    minimum_students = float("inf")

    for emp in employees:

        employee_name = emp[1]

        count_query = f"""
        SELECT COUNT(*)
        FROM student
        WHERE mentor='{employee_name}'
        """

        count = execute_query(count_query, "student")

        student_count = count[0][0]

        if student_count < minimum_students:
            minimum_students = student_count
            assigned_mentor = employee_name

    return assigned_mentor