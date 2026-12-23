class Employee:

    def __init__(self, name, employee_id, basic_salary):
        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary

    # Calculate Allowance
    def calculate_allowance(self):
        return self.basic_salary * 0.10

    # Calculate Bonus
    def calculate_bonus(self):
        if self.basic_salary >= 50000:
            return 5000
        else:
            return 2000

    # Calculate Tax Deduction
    def calculate_tax(self):
        if self.basic_salary >= 100000:
            return self.basic_salary * 0.05
        else:
            return 0

    # Calculate Net Salary
    def calculate_net_salary(self):
        allowance = self.calculate_allowance()
        bonus = self.calculate_bonus()
        tax = self.calculate_tax()

        net_salary = self.basic_salary + allowance + bonus - tax

        return net_salary

    # Display Salary Slip
    def display_salary_slip(self):

        print("\n========== EMPLOYEE SALARY SLIP ==========")

        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)

        print("Basic Salary: Rs.", self.basic_salary)
        print("Allowance: Rs.", self.calculate_allowance())
        print("Bonus: Rs.", self.calculate_bonus())
        print("Tax Deduction: Rs.", self.calculate_tax())

        print("------------------------------------------")

        print("Net Salary: Rs.", self.calculate_net_salary())

        print("==========================================")


# Taking Input from User

name = input("Enter Employee Name: ")
employee_id = input("Enter Employee ID: ")

basic_salary = float(input("Enter Basic Salary: "))


# Creating Object

employee1 = Employee(name, employee_id, basic_salary)


# Display Salary Slip

employee1.display_salary_slip()