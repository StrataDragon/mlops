import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

emp_conn = sqlite3.connect("employee.db")
stu_conn = sqlite3.connect("student.db")

employees = pd.read_sql("SELECT * FROM employee", emp_conn)
students = pd.read_sql("SELECT * FROM student", stu_conn)

emp_conn.close()
stu_conn.close()

departments = sorted(students["department"].unique())

summary = []

for dept in departments:

    dept_students = students[students["department"] == dept]
    dept_employees = employees[employees["department"] == dept]

    student_count = len(dept_students)
    employee_count = len(dept_employees)

    fees_collected = dept_students["fees"].sum()
    salary_expense = dept_employees["salary"].sum() * 12

    profit = fees_collected - salary_expense

    summary.append([
        dept,
        student_count,
        employee_count,
        fees_collected,
        salary_expense,
        profit
    ])

df = pd.DataFrame(
    summary,
    columns=[
        "Department",
        "Students",
        "Employees",
        "Fees Collected",
        "Salary Expense",
        "Profit/Loss"
    ]
)

print("\nDepartment Financial Summary\n")
print(df)

# Convert rupees to lakhs
df["Fees (Lakhs)"] = df["Fees Collected"] / 100000
df["Salary (Lakhs)"] = df["Salary Expense"] / 100000
df["Profit (Lakhs)"] = df["Profit/Loss"] / 100000

# ---------------------- Graph 1 ----------------------

x = np.arange(len(df))
width = 0.35

plt.figure(figsize=(8,5))

plt.bar(
    x - width/2,
    df["Fees (Lakhs)"],
    width,
    label="Fees Collected"
)

plt.bar(
    x + width/2,
    df["Salary (Lakhs)"],
    width,
    label="Salary Expense"
)

plt.xticks(x, df["Department"])
plt.xlabel("Department")
plt.ylabel("Amount (Lakhs ₹)")
plt.title("Department-wise Fees vs Salary Expense")
plt.legend()

plt.tight_layout()
plt.show()


# ---------------------- Graph 2 ----------------------

plt.figure(figsize=(8,5))

colors = []

for value in df["Profit (Lakhs)"]:
    if value >= 0:
        colors.append("green")
    else:
        colors.append("red")

bars = plt.bar(
    df["Department"],
    df["Profit (Lakhs)"],
    color=colors
)

plt.axhline(0, color="black")

plt.title("Department-wise Profit / Loss")
plt.xlabel("Department")
plt.ylabel("Profit / Loss (Lakhs ₹)")

for bar in bars:
    height = bar.get_height()

    if height >= 0:
        plt.text(
            bar.get_x() + bar.get_width()/2,
            height,
            f"{height:.1f} L",
            ha="center",
            va="bottom"
        )
    else:
        plt.text(
            bar.get_x() + bar.get_width()/2,
            height,
            f"{height:.1f} L",
            ha="center",
            va="top"
        )

plt.tight_layout()
plt.show()