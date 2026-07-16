import student
import csv


def csv_convert():

    data = student.view_student()

    if data is None:
        return

    if len(data) == 0:
        print("No student data to export.")
        return

    with open("Student.csv", "w", newline="") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "Student ID",
            "Student Name",
            "Age",
            "Department",
            "Mentor",
            "Fees"
        ])

        writer.writerows(data)

    print("Student Data Saved Successfully.")