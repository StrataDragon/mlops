import employee
import csv

def csv_convert():

    data = employee.view_employee()

    if data is None:
        return

    if len(data) == 0:
        print("No employee data to export.")
        return

    with open("Employee.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow([
            "Employee ID",
            "Employee Name",
            "Department",
            "Employee Salary",
            "Experience"
        ])

        writer.writerows(data)

    print("Employee Data Saved Successfully.")