from student_manager import StudentManager

manager = StudentManager()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        try:
            name = input("Name: ")
            age = int(input("Age: "))
            course = input("Course: ")
            email = input("Email: ")

            manager.add_student(name, age, course, email)

        except ValueError:
            print("❌ Age must be a number!")

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        student_id = int(input("Enter ID to update: "))
        name = input("New Name: ")
        age = int(input("New Age: "))
        course = input("New Course: ")
        email = input("New Email: ")
        manager.update_student(student_id, name, age, course, email)

    elif choice == "4":
        student_id = int(input("Enter ID to delete: "))
        manager.delete_student(student_id)

    elif choice == "5":
        student_id = int(input("Enter ID to search: "))
        manager.search_student(student_id)

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")