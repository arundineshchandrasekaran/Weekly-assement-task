# 1. Employee data

employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"},
]

# 2. Function using *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    """
    Calculate a bonus.

    salary * rate = basic bonus
    extras         = additional bonus amounts
    options['cap'] = maximum allowed bonus
    """
    total_bonus = salary * rate + sum(extras)

    if "cap" in options:
        total_bonus = min(total_bonus, options["cap"])

    return total_bonus

# 3. Custom exception

class InvalidSalaryError(Exception):
    """Raised when an employee salary is negative."""
    pass

# 4. Employee class

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Monthly salary: {self.salary}"

# 5. Manager class - inheritance and method overriding

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    # This overrides Employee.get_details()
    def get_details(self):
        return (
            f"Manager: {self.name}, Monthly salary: {self.salary}, "
            f"Team size: {self.team_size}"
        )

# 6. Main program

def main():
    print("=" * 55)
    print("WEEK 1 - TASK 1: PYTHON CORE, OOP AND ERRORS")
    print("=" * 55)

    # Function demonstration
    print("\n1. BONUS FUNCTION")
    employee_bonus = bonus(30000, 0.10, 500, 1000, cap=4000)
    print(f"Bonus for salary 30000: {employee_bonus}")

    # Class and inheritance demonstration
    print("\n2. EMPLOYEE AND MANAGER CLASSES")
    employee = Employee("Arun", 30000)
    manager = Manager("Priya", 80000, 5)

    print(employee.get_details())
    print(f"Annual salary: {employee.annual_salary()}")
    print(manager.get_details())

    # Custom exception with try/except/finally
    print("\n3. CUSTOM EXCEPTION")
    try:
        invalid_employee = Employee("Test Employee", -500)
    except InvalidSalaryError as error:
        print(f"Error: {error}")
    finally:
        print("Transaction finished")

    # List comprehension: salary above 50000
    print("\n4. LIST COMPREHENSION")
    high_salary_names = [
        employee["name"]
        for employee in employees
        if employee["salary"] > 50000
    ]
    print(f"Above 50000: {high_salary_names}")

    # map() and lambda: add a 10% raise to each salary
    print("\n5. MAP AND LAMBDA - 10% RAISE")
    original_salaries = [employee["salary"] for employee in employees]
    increased_salaries = list(map(lambda salary: salary * 1.10, original_salaries))
    print(f"Original salaries: {original_salaries}")
    print(f"After 10% raise: {[round(salary, 2) for salary in increased_salaries]}")

    # filter(): keep employees from Chennai
    print("\n6. FILTER - CHENNAI EMPLOYEES")
    chennai_employees = list(
        filter(lambda employee: employee["city"] == "Chennai", employees)
    )
    chennai_names = [employee["name"] for employee in chennai_employees]
    print(f"Chennai: {chennai_names}")

    # for loop: continue skips salary 0; break stops after first salary > 85000
    print("\n7. FOR LOOP WITH CONTINUE AND BREAK")
    salaries_for_loop = [30000, 0, 45000, 60000, 90000, 52000, 68000]

    for salary in salaries_for_loop:
        if salary == 0:
            print("Skipping salary 0")
            continue

        print(f"Checking salary: {salary}")

        if salary > 85000:
            print(f"Found salary above 85000: {salary}. Stopping loop.")
            break

    print("\n" + "=" * 55)
    print("TASK 1 PROGRAM FINISHED")
    print("=" * 55)


if __name__ == "__main__":
    main()