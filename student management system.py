# ========== STUDENT MANAGEMENT SYSTEM ==========

class Student:
    def __init__(self, roll_no, name, course, subjects, attendance):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.subjects = subjects
        self.attendance = attendance

        self.total_marks = sum(subjects.values())
        self.percentage = self.total_marks / len(subjects)

        # Grade Calculation
        if self.percentage >= 90:
            self.grade = "A+"
        elif self.percentage >= 75:
            self.grade = "A"
        elif self.percentage >= 60:
            self.grade = "B"
        elif self.percentage >= 40:
            self.grade = "C"
        else:
            self.grade = "Fail"

    def display(self):
        print(f"\nRoll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Course  : {self.course}")

        print("Subject Wise Marks:")
        for sub, marks in self.subjects.items():
            print(f"{sub} : {marks}")

        print(f"Total Marks : {self.total_marks}")
        print(f"Percentage  : {self.percentage:.2f}%")
        print(f"Grade       : {self.grade}")
        print(f"Attendance  : {self.attendance}%")


class StudentManagementSystem:

    def __init__(self):
        self.students = []

    # ================= ADD STUDENT =================
    def add_student(self):

        roll_no = int(input("Enter Roll No: "))

        # Prevent duplicate roll numbers
        for student in self.students:
            if student.roll_no == roll_no:
                print("Roll Number already exists!")
                return

        name = input("Enter Student Name: ")
        course = input("Enter Course: ")

        subjects = {}

        n = int(input("Enter Number of Subjects: "))

        for i in range(n):
            sub = input(f"Enter Subject {i+1} Name: ")
            marks = float(input(f"Enter {sub} Marks: "))
            subjects[sub] = marks

        attendance = float(input("Enter Attendance Percentage: "))

        student = Student(
            roll_no,
            name,
            course,
            subjects,
            attendance
        )

        self.students.append(student)

        print("Student added successfully!")

    # ================= DISPLAY =================
    def display_students(self):

        if not self.students:
            print("No student records found!")
            return

        for student in self.students:
            student.display()

    # ================= SEARCH =================
    def search_student(self):

        roll_no = int(input("Enter Roll No to search: "))

        for student in self.students:
            if student.roll_no == roll_no:
                print("Student Found!")
                student.display()
                return

        print("Student not found!")

    # ================= UPDATE =================
    def update_student(self):

        roll_no = int(input("Enter Roll No to update: "))

        for student in self.students:

            if student.roll_no == roll_no:

                student.name = input("Enter New Name: ")
                student.course = input("Enter New Course: ")

                subjects = {}

                n = int(input("Enter Number of Subjects: "))

                for i in range(n):
                    sub = input(f"Enter Subject {i+1}: ")
                    marks = float(input(f"Enter {sub} Marks: "))
                    subjects[sub] = marks

                student.subjects = subjects
                student.total_marks = sum(subjects.values())
                student.percentage = (
                    student.total_marks / len(subjects)
                )

                attendance = float(
                    input("Enter Attendance Percentage: ")
                )

                student.attendance = attendance

                # Update Grade
                if student.percentage >= 90:
                    student.grade = "A+"
                elif student.percentage >= 75:
                    student.grade = "A"
                elif student.percentage >= 60:
                    student.grade = "B"
                elif student.percentage >= 40:
                    student.grade = "C"
                else:
                    student.grade = "Fail"

                print("Student updated successfully!")
                return

        print("Student not found!")

    # ================= DELETE =================
    def delete_student(self):

        roll_no = int(input("Enter Roll No to delete: "))

        for student in self.students:

            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")

    # ================= AVERAGE MARKS =================
    def average_marks(self):

        if not self.students:
            print("No student records found!")
            return

        total = 0

        for student in self.students:
            total += student.percentage

        avg = total / len(self.students)

        print(f"Average Percentage = {avg:.2f}%")

    # ================= TOPPER =================
    def topper_student(self):

        if not self.students:
            print("No student records found!")
            return

        topper = max(
            self.students,
            key=lambda student: student.percentage
        )

        print("\n===== TOPPER STUDENT =====")
        topper.display()

    # ================= COUNT STUDENTS =================
    def total_students(self):

        print(f"Total Students = {len(self.students)}")


# ================= LOGIN SYSTEM =================

username = "danisha khanam"
password = "786"

print("======= LOGIN SYSTEM =======")

u = input("Enter Username: ")
p = input("Enter Password: ")

if u == username and p == password:

    print("Login Successful!")

    sms = StudentManagementSystem()

    while True:

        print("\n======= STUDENT MANAGEMENT SYSTEM =======")

        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Average Marks")
        print("7. Display Topper")
        print("8. Count Total Students")
        print("9. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            sms.add_student()

        elif choice == 2:
            sms.display_students()

        elif choice == 3:
            sms.search_student()

        elif choice == 4:
            sms.update_student()

        elif choice == 5:
            sms.delete_student()

        elif choice == 6:
            sms.average_marks()

        elif choice == 7:
            sms.topper_student()

        elif choice == 8:
            sms.total_students()

        elif choice == 9:
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

else:
    print("Invalid Username or Password!")