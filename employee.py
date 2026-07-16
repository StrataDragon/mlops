from sql import execute_query


def create_employee():

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Employee Salary: "))
    experience = int(input("Enter Employee Experience: "))

    query = f"""
    INSERT INTO employee(id,name,department,salary,experience)
    VALUES({emp_id},'{name}','{department}',{salary},{experience})
    """

    result = execute_query(query, "employee")

    if result:
        print("Employee Added Successfully")


def view_employee():

    query = "SELECT * FROM employee"

    rows = execute_query(query, "employee")

    if rows is None:
        return None

    if len(rows) == 0:
        print("No Employee Records Found.")
        return []

    print("\n========== Employee Details ==========")

    for row in rows:
        print("----------------------------")
        print("Employee ID :", row[0])
        print("Name        :", row[1])
        print("Department  :", row[2])
        print("Salary      :", row[3])
        print("Experience  :", row[4])

    return rows


def update_employee():

    emp_id = int(input("Enter Employee ID to Update: "))

    name = input("Enter New Name: ")
    department = input("Enter New Department: ")
    salary = float(input("Enter New Salary: "))
    experience = int(input("Enter New Experience: "))

    query = f"""
    UPDATE employee
    SET
        name='{name}',
        department='{department}',
        salary={salary},
        experience={experience}
    WHERE id={emp_id}
    """

    result = execute_query(query, "employee")

    if result:
        print("Employee Updated Successfully")
    else:
        print("Employee Not Found")


def delete_employee():

    emp_id = int(input("Enter Employee ID to Delete: "))

    query = f"""
    DELETE FROM employee
    WHERE id={emp_id}
    """

    result = execute_query(query, "employee")

    if result:
        print("Employee Deleted Successfully")
    else:
        print("Employee Not Found")