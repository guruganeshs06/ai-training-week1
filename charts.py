
import pandas as pd
import matplotlib.pyplot as plt

# Read employees.csv file
df = pd.read_csv("employees.csv")


#  BAR CHART - Average salary per department

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
for i, value in enumerate(avg_salary.values):
    plt.text(i, value, str(int(value)), ha="center", va="bottom")

plt.savefig("average_salary.png")
plt.show()


# HISTOGRAM - Salary distribution

plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.savefig("salary_histogram.png")
plt.show()


#  SCATTER PLOT - ID vs Salary by department

plt.figure(figsize=(8, 5))

for department in df["department"].unique():
    dept_data = df[df["department"] == department]

    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.savefig("employee_scatter.png")
plt.show()


#  LINE CHART - Monthly sales

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("monthly_sales.png")
plt.show()

print("All 4 charts saved successfully!")
