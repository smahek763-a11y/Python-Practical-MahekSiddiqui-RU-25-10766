
# Base Class
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary:", round(self.calculate_salary(), 2))


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


# Intern Employee
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend,
                 attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor


# Store mixed employee objects
employees = []

while True:
    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        salary = float(input("Base Salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))

        emp = FullTimeEmployee(
            emp_id, name, dept, salary, hra, da, bonus
        )
        employees.append(emp)
        print("Full Time Employee Added!")

    elif choice == "2":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        rate = float(input("Hourly Rate: "))
        hours = float(input("Hours Worked: "))

        emp = PartTimeEmployee(
            emp_id, name, dept, rate, hours
        )
        employees.append(emp)
        print("Part Time Employee Added!")

    elif choice == "3":
        emp_id = input("Employee ID: ")
        name = input("Employee Name: ")
        dept = input("Department: ")
        stipend = float(input("Fixed Stipend: "))
        attendance = float(input("Attendance Factor (0 to 1): "))

        if not 0 <= attendance <= 1:
            print("Attendance factor must be between 0 and 1.")
            continue

        emp = Intern(
            emp_id, name, dept, stipend, attendance
        )
        employees.append(emp)
        print("Intern Added!")

    elif choice == "4":
        if not employees:
            print("No employees found.")
            continue

        total_expenditure = 0

        print("\n========== MONTHLY PAYROLL REPORT ==========")

        for emp in employees:
            print("\n-----------------------------")
            emp.display_info()
            total_expenditure += emp.calculate_salary()

        print("\n================================")
        print("Total Monthly Expenditure:",
              round(total_expenditure, 2))
        print("================================")

    elif choice == "5":
        print("Exiting Payroll System!")
        break

    else:
        print("Invalid Choice! Try Again.")
