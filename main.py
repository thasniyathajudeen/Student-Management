from student import Student

students = []

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        course = input("Enter Course: ")

        s = Student(roll, name, course)
        students.append(s)

        print("Student added successfully!")

    elif choice == "2":
        for s in students:
            s.display()
            print("------------")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")