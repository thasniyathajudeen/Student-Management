
from student import Student

students = []

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        course = input("Enter Course: ")

        s = Student(roll, name, course)
        students.append(s)

        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No students found!")
        else:
            for s in students:
                s.display()
                print("------------")

    elif choice == "3":
        roll = input("Enter Roll Number to search: ")

        found = False

        for s in students:
            if s.roll_no == roll:
                print("Student Found!")
                s.display()
                found = True
                break

        if not found:
            print("Student not found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
# This is a temporary change for Git stash demonstration
print("Welcome to Student Management System")