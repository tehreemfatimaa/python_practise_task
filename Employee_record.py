class Employee:

    def __init__(self, emp_id, name, age, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def display(self):
        print("\n---------- EMPLOYEE DETAILS ----------")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary: Rs.", self.salary)
        print("--------------------------------------")


class EmployeeManagement:

    FILE_NAME = "employees.txt"

    # Add Employee
    def add_employee(self):

        emp_id = input("Enter Employee ID: ")

        if self.find_employee(emp_id):
            print("Employee ID already exists!")
            return

        name = input("Enter Employee Name: ")
        age = input("Enter Age: ")
        department = input("Enter Department: ")
        salary = input("Enter Salary: ")

        employee = Employee(emp_id, name, age, department, salary)

        with open(self.FILE_NAME, "a") as file:
            file.write(
                f"{employee.emp_id},{employee.name},{employee.age},"
                f"{employee.department},{employee.salary}\n"
            )

        print("\nEmployee added successfully!")

    # Find Employee
    def find_employee(self, emp_id):

        try:
            with open(self.FILE_NAME, "r") as file:

                for record in file:
                    details = record.strip().split(",")

                    if details[0] == emp_id:
                        return details

        except FileNotFoundError:
            return None

        return None

    # View All Employees
    def view_employees(self):

        try:
            with open(self.FILE_NAME, "r") as file:
                records = file.readlines()

            if not records:
                print("\nNo employee records found.")
                return

            for record in records:

                details = record.strip().split(",")

                employee = Employee(
                    details[0],
                    details[1],
                    details[2],
                    details[3],
                    details[4]
                )

                employee.display()

        except FileNotFoundError:
            print("\nNo employee records found.")

    # Search Employee
    def search_employee(self):

        emp_id = input("Enter Employee ID: ")

        details = self.find_employee(emp_id)

        if details:

            employee = Employee(
                details[0],
                details[1],
                details[2],
                details[3],
                details[4]
            )

            employee.display()

        else:
            print("\nEmployee not found!")

    # Update Employee
    def update_employee(self):

        emp_id = input("Enter Employee ID to update: ")

        try:
            with open(self.FILE_NAME, "r") as file:
                records = file.readlines()

            found = False
            updated_records = []

            for record in records:

                details = record.strip().split(",")

                if details[0] == emp_id:

                    found = True

                    print("\nEnter New Employee Details")

                    name = input("Enter New Name: ")
                    age = input("Enter New Age: ")
                    department = input("Enter New Department: ")
                    salary = input("Enter New Salary: ")

                    updated_records.append(
                        f"{emp_id},{name},{age},{department},{salary}\n"
                    )

                else:
                    updated_records.append(record)

            if found:

                with open(self.FILE_NAME, "w") as file:
                    file.writelines(updated_records)

                print("\nEmployee updated successfully!")

            else:
                print("\nEmployee not found!")

        except FileNotFoundError:
            print("\nNo employee records found.")

    # Delete Employee
    def delete_employee(self):

        emp_id = input("Enter Employee ID to delete: ")

        try:
            with open(self.FILE_NAME, "r") as file:
                records = file.readlines()

            found = False
            updated_records = []

            for record in records:

                details = record.strip().split(",")

                if details[0] == emp_id:
                    found = True

                else:
                    updated_records.append(record)

            if found:

                with open(self.FILE_NAME, "w") as file:
                    file.writelines(updated_records)

                print("\nEmployee deleted successfully!")

            else:
                print("\nEmployee not found!")

        except FileNotFoundError:
            print("\nNo employee records found.")


# Main Program

management = EmployeeManagement()

while True:

    print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        management.add_employee()

    elif choice == "2":
        management.view_employees()

    elif choice == "3":
        management.search_employee()

    elif choice == "4":
        management.update_employee()

    elif choice == "5":
        management.delete_employee()

    elif choice == "6":
        print("\nThank you for using Employee Management System!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")