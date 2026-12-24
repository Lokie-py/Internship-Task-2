students = []

while True:
    
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        course = input("Enter Course: ")

        student = {
            "id": student_id,
            "name": name,
            "course": course
        }

        students.append(student)
        print("Student added successfully")

    elif choice == "2":
        if len(students) == 0:
            print("No students found")
        else:
            for student in students:
                print(student)

    elif choice == "3":
        student_id = input("Enter Student ID to update: ")

        found = False

        for student in students:
            if student["id"] == student_id:
                student["name"] = input("Enter new name: ")
                student["course"] = input("Enter new course: ")
                print("Student updated successfully")
                found = True
                break

        if not found:
            print("Student not found")

    elif choice == "4":
        student_id = input("Enter Student ID to delete: ")

        found = False

        for student in students:
            if student["id"] == student_id:
                students.remove(student)
                print("Student deleted successfully")
                found = True
                break

        if not found:
            print("Student not found")

    elif choice == "5":
        print("Exiting program")
        break

    else:
        print("Invalid choice")