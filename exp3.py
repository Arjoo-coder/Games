class Student:
    def __init__(self, rollno, name, stu_class):
        self.rollno = rollno
        self.name = name
        self.stu_class = stu_class

    def display(self):
        print(f"Roll No: {self.rollno}, Name: {self.name}, Class: {self.stu_class}")


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        rollno = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        stu_class = input("Enter Class: ")
        student = Student(rollno, name, stu_class)
        self.students.append(student)
        print("Student added successfully!\n")

    def show_all_students(self):
        if not self.students:
            print("No student records found.\n")
            return

        print("\n--- All Students ---")
        for student in self.students:
            student.display()
        print()

    def search_student(self):
        rollno = input("Enter Roll Number to search: ")
        found = False

        for student in self.students:
            if student.rollno == rollno:
                print("\nStudent Found:")
                student.display()
                found = True
                break

        if not found:
            print("Student not found.\n")


# Main program with menu
def main():
    sm = StudentManagement()

    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            sm.add_student()
        elif choice == '2':
            sm.show_all_students()
        elif choice == '3':
            sm.search_student()
        elif choice == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Run the program
main()
