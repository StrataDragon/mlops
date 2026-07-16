import employee
import student
import csv_export
import student_csv_export


while True:

    print("\n========== Management System ==========")
    print("1. Employee Management")
    print("2. Student Management")
    print("3. Exit")

    try:

        choice = int(input("Enter your choice: "))

        match choice:

            case 1:

                while True:

                    print("\n========== Employee Management ==========")
                    print("1. Create Employee")
                    print("2. View Employee")
                    print("3. Update Employee")
                    print("4. Delete Employee")
                    print("5. Export Employee CSV")
                    print("6. Back")

                    emp_choice = int(input("Enter your choice: "))

                    match emp_choice:

                        case 1:
                            employee.create_employee()

                        case 2:
                            employee.view_employee()

                        case 3:
                            employee.update_employee()

                        case 4:
                            employee.delete_employee()

                        case 5:
                            csv_export.csv_convert()

                        case 6:
                            break

                        case _:
                            print("Invalid Choice")

            case 2:

                while True:

                    print("\n========== Student Management ==========")
                    print("1. Create Student")
                    print("2. View Student")
                    print("3. Update Student")
                    print("4. Delete Student")
                    print("5. Export Student CSV")
                    print("6. Back")

                    stu_choice = int(input("Enter your choice: "))

                    match stu_choice:

                        case 1:
                            student.create_student()

                        case 2:
                            student.view_student()

                        case 3:
                            student.update_student()

                        case 4:
                            student.delete_student()

                        case 5:
                            student_csv_export.csv_convert()

                        case 6:
                            break

                        case _:
                            print("Invalid Choice")

            case 3:
                print("Thank You...")
                break

            case _:
                print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number.")