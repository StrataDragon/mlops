import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

emp_conn = sqlite3.connect("employee.db")
stu_conn = sqlite3.connect("student.db")

employees = pd.read_sql("SELECT * FROM employee", emp_conn)
students = pd.read_sql("SELECT * FROM student", stu_conn)

emp_conn.close()
stu_conn.close()

increase = [0, 10, 20, 30]

departments = ["CSE", "ISE", "AIML"]
colors = ["red", "blue", "green"]

plt.figure(figsize=(8,5))
for dept, color in zip(departments, colors):

    emp = employees[employees["department"] == dept]
    stu = students[students["department"] == dept]

    if len(emp) == 0 or len(stu) == 0:
        continue

    avg_salary = emp["salary"].mean()
    students_count = len(stu)

    salary_expense = []

    for percent in increase:

        new_students = students_count * (1 + percent / 100)
        staff_needed = new_students / 20

        salary_expense.append(staff_needed * avg_salary)

    plt.plot(increase, salary_expense,
             marker="o",
             color=color,
             label=dept)

plt.title("Salary Expense vs Student Increase")
plt.xlabel("Student Increase (%)")
plt.ylabel("Salary Expense")
plt.legend()
plt.grid(True)

plt.show()

