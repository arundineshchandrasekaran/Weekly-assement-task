
import pandas as pd

# Load employee data from Task-02 folder
df = pd.read_csv("../Task-02/employees.csv")

# Display employee data
print("Employee Data:")
print(df)

# Display basic information
print("\nData Information:")
df.info()

# Display statistical information
print("\nStatistical Description:")
print(df.describe())

# Select rows using loc
print("\nEmployee Details using loc:")
print(df.loc[0:3, ["name", "department", "salary"]])

# Select rows using iloc
print("\nEmployee Details using iloc:")
print(df.iloc[0:3, 0:3])

# Filter employees earning above 50000
print("\nEmployees earning above 50000:")
high_salary = df[df["salary"] > 50000]
print(high_salary)

# Filter employees from Chennai
print("\nEmployees from Chennai:")
chennai_employees = df[df["city"] == "Chennai"]
print(chennai_employees)
print("\nOriginal Dirty Data:")
dirty_df = pd.read_csv("employees_dirty.csv")
print(dirty_df)

# Check missing values
print("\nMissing Values:")
print(dirty_df.isnull().sum())

# Calculate median salary
median_salary = dirty_df["salary"].median()

# Fill missing salaries with median
dirty_df["salary"] = dirty_df["salary"].fillna(median_salary)

# Remove duplicate rows
dirty_df = dirty_df.drop_duplicates()

# Correct data types
dirty_df["id"] = dirty_df["id"].astype(int)
dirty_df["salary"] = dirty_df["salary"].astype(int)

print("\nCleaned Employee Data:")
print(dirty_df)

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(dirty_df.isnull().sum())

print("\nTotal Rows After Cleaning:", len(dirty_df))
# Department-wise employee analysis

print("\nDepartment-wise Summary:")

department_summary = dirty_df.groupby("department").agg(
    headcount=("salary", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print(department_summary)
# Load department details
departments_df = pd.read_csv("departments.csv")

# Inner Join
print("\nINNER JOIN:")
inner_join = pd.merge(dirty_df, departments_df, on="department", how="inner")
print(inner_join)

# Left Join
print("\nLEFT JOIN:")
left_join = pd.merge(dirty_df, departments_df, on="department", how="left")
print(left_join)

# Outer Join
print("\nOUTER JOIN:")
outer_join = pd.merge(dirty_df, departments_df, on="department", how="outer")
print(outer_join)

# Find departments with no employees
print("\nDepartments with No Employees:")
employee_departments = dirty_df["department"].unique()

empty_departments = departments_df[
    ~departments_df["department"].isin(employee_departments)
]

print(empty_departments)
import matplotlib.pyplot as plt
import os

# Create folder to save charts
os.makedirs("figures", exist_ok=True)

# 1. Bar Chart
plt.figure(figsize=(8, 5))
department_summary["average_salary"].plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend(["Average Salary"])
plt.tight_layout()
plt.savefig("figures/bar_chart.png")
plt.show()

print("Insight: IT has the highest average salary.")

# 2. Histogram
plt.figure(figsize=(8, 5))
dirty_df["salary"].plot(kind="hist", bins=5)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend(["Salary"])
plt.tight_layout()
plt.savefig("figures/histogram.png")
plt.show()

print("Insight: Most employee salaries are between 30000 and 60000.")

# 3. Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(dirty_df["id"], dirty_df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("figures/scatter_plot.png")
plt.show()

print("Insight: Employee 5 has the highest salary.")

# 4. Line Chart
plt.figure(figsize=(8, 5))
plt.plot(dirty_df["name"], dirty_df["salary"], marker="o", label="Salary")
plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("figures/line_chart.png")
plt.show()

print("Insight: Karthik has the highest salary.")