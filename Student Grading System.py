class Student:

    def __init__(self, name, roll_no, subjects):
        self.name = name
        self.roll_no = roll_no
        self.subjects = subjects

    # Calculate total marks
    def calculate_total(self):
        return sum(self.subjects.values())

    # Calculate percentage
    def calculate_percentage(self):
        total = self.calculate_total()
        return (total / (len(self.subjects) * 100)) * 100

    # Assign grade
    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 80:
            return "A+"
        elif percentage >= 70:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "Fail"

    # Display student result
    def display_result(self):
        print("\n========== STUDENT RESULT ==========")

        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)

        print("\nSubject-wise Marks:")

        for subject, marks in self.subjects.items():
            print(subject, ":", marks)

        print("------------------------------------")
        print("Total Marks:", self.calculate_total())
        print("Percentage:", self.calculate_percentage(), "%")
        print("Grade:", self.calculate_grade())

        print("====================================")


# Taking input from user

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

subjects = {}

for i in range(5):
    subject_name = input(f"Enter Subject {i+1} Name: ")
    marks = int(input(f"Enter Marks in {subject_name}: "))

    subjects[subject_name] = marks


# Creating object
student1 = Student(name, roll_no, subjects)

# Displaying result
student1.display_result()