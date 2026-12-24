import json

filename = "students.txt"

while True:
    print("\n===== FILE HANDLING =====")
    print("1. Add Student Record")
    print("2. View Student Records")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        course = input("Enter student course: ")

        student = {"name": name, "age": age, "course": course}

        with open(filename, "a") as file:
            file.write(json.dumps(student) + "\n")

        print("Student record saved successfully")

    elif choice == "2":
        try:
            with open(filename, "r") as file:
                records = file.readlines()

                if len(records) == 0:
                    print("No records found")
                else:
                    for record in records:
                        print(json.loads(record))

        except FileNotFoundError:
            print("File does not exist")

    elif choice == "3":
        break

    else:
        print("Invalid choice")
